/*
 * Native CLEO-Compatible Runtime for GTA SA Android PC Port (ARM64)
 *
 * Loads .cs (PC CLEO), .csa (Android CLEO auto-start), and .csi (Android CLEO
 * menu-invoked) scripts from <game_dir>/cleo/, plus .fxt custom text files from
 * <game_dir>/cleo/cleo_text/ and modular ARM64 .so plugins from
 * <game_dir>/cleo/plugins/.
 *
 * Scripts run in their own CleoScriptInstance pool (separate from
 * CTheScripts::ScriptsArray) so main.scm save files are never corrupted.
 */
#include "cleo_runtime.h"
#include "cleo_plugin_api.h"

#include "Control/script.h"
#include "Control/commands.h"
#include "Core/Timer.h"
#include "Core/Game.h"

#include <ctype.h>
#include <dirent.h>
#include <dlfcn.h>
#include <pthread.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>
#include <sys/stat.h>

#include <string>
#include <vector>

#define CLEO_MAX_SCRIPTS 64
#define CLEO_EXTENDED_LOCALS 42
#define CLEO_SHARED_VARS 1024
#define CLEO_MAX_FXT_ENTRIES 1024
#define CLEO_MAX_CUSTOM_OPCODES 512

extern Int32 ScriptParams[NUM_SCRIPT_PARAMS];

namespace
{

static void SortStrings(std::vector<std::string> &v)
{
    for (size_t i = 1; i < v.size(); ++i) {
        std::string key = v[i];
        size_t j = i;
        while (j > 0 && v[j - 1] > key) {
            v[j] = v[j - 1];
            --j;
        }
        v[j] = key;
    }
}

struct CleoScriptInstance
{
    bool used;
    bool enabled;
    CleoScriptType type;
    CleoScriptStatus status;
    std::string filename;
    std::string fullPath;
    std::vector<uint8_t> bytecode;
    CRunningScript runner;
    Int32 extendedLocals[CLEO_EXTENDED_LOCALS];
    uint32_t opcodesExecuted;
    uint16_t lastUnsupportedOpcode;

    CleoScriptInstance()
        : used(false), enabled(true), type(CLEO_TYPE_CS), status(CLEO_STATUS_IDLE),
          opcodesExecuted(0), lastUnsupportedOpcode(0)
    {
        memset(extendedLocals, 0, sizeof(extendedLocals));
    }
};

struct FxtEntry
{
    char key[32];
    std::string value;
};

struct CustomOpcodeEntry
{
    uint16_t opcode;
    CleoOpcodeHandler handler;
};

struct PendingInvoke
{
    int index;
    int action; /* 1 = invoke, 2 = stop */
};

pthread_mutex_t g_cleoMutex = PTHREAD_MUTEX_INITIALIZER;
bool g_cleoInitialised = false;
bool g_cleoEnabled = true;
std::string g_baseDir;
std::string g_cleoDir;

CleoScriptInstance g_scripts[CLEO_MAX_SCRIPTS];
int g_scriptCount = 0;

Int32 g_sharedVars[CLEO_SHARED_VARS];
FxtEntry g_fxtEntries[CLEO_MAX_FXT_ENTRIES];
int g_fxtCount = 0;

CustomOpcodeEntry g_customOpcodes[CLEO_MAX_CUSTOM_OPCODES];
int g_customOpcodeCount = 0;

std::vector<PendingInvoke> g_pendingInvokes;
bool g_pendingReload = false;

bool EndsWithNoCase(const std::string &s, const char *suffix)
{
    size_t len = strlen(suffix);
    return s.size() >= len && strcasecmp(s.c_str() + s.size() - len, suffix) == 0;
}

bool IsDirectory(const std::string &path)
{
    struct stat st;
    return stat(path.c_str(), &st) == 0 && S_ISDIR(st.st_mode);
}

bool IsRegularFile(const std::string &path)
{
    struct stat st;
    return stat(path.c_str(), &st) == 0 && S_ISREG(st.st_mode);
}

void EnsureDir(const std::string &path)
{
    if (!IsDirectory(path))
        mkdir(path.c_str(), 0775);
}

std::string Trim(const std::string &s)
{
    size_t a = s.find_first_not_of(" \t\r\n");
    if (a == std::string::npos)
        return std::string();
    size_t b = s.find_last_not_of(" \t\r\n");
    return s.substr(a, b - a + 1);
}

/* Reads <game_dir>/cleo/mods.conf: lines of `filename=1` or `filename=0`. */
bool IsModEnabledInConf(const std::string &confPath, const std::string &filename)
{
    FILE *f = fopen(confPath.c_str(), "r");
    if (!f)
        return true;

    bool enabled = true;
    char line[1024];
    while (fgets(line, sizeof(line), f)) {
        std::string t = Trim(line);
        if (t.empty() || t[0] == '#' || t[0] == ';' || t[0] == '[')
            continue;
        size_t eq = t.find('=');
        if (eq == std::string::npos)
            continue;
        std::string key = Trim(t.substr(0, eq));
        std::string val = Trim(t.substr(eq + 1));
        if (strcasecmp(key.c_str(), filename.c_str()) == 0) {
            enabled = (val != "0" && strcasecmp(val.c_str(), "false") != 0);
            break;
        }
    }
    fclose(f);
    return enabled;
}

void LoadFxtFile(const std::string &path)
{
    FILE *f = fopen(path.c_str(), "r");
    if (!f)
        return;

    char line[2048];
    int added = 0;
    while (fgets(line, sizeof(line), f)) {
        std::string t = Trim(line);
        if (t.empty() || t[0] == '#' || t[0] == ';')
            continue;
        size_t sp = t.find_first_of(" \t");
        if (sp == std::string::npos)
            continue;
        std::string key = t.substr(0, sp);
        std::string val = Trim(t.substr(sp + 1));
        if (!key.empty()) {
            PortCleoAddFxt(key.c_str(), val.c_str());
            added++;
        }
    }
    fclose(f);
    CleoLog("fxt: loaded %d entries from %s", added, path.c_str());
}

void LoadFxtDirectory(const std::string &dirPath)
{
    DIR *dir = opendir(dirPath.c_str());
    if (!dir)
        return;
    std::vector<std::string> files;
    while (struct dirent *e = readdir(dir)) {
        if (e->d_name[0] == '.')
            continue;
        std::string p = dirPath + "/" + e->d_name;
        if (IsRegularFile(p) && EndsWithNoCase(p, ".fxt"))
            files.push_back(p);
    }
    closedir(dir);
    SortStrings(files);
    for (size_t i = 0; i < files.size(); i++)
        LoadFxtFile(files[i]);
}

void LoadCleoPlugins(const std::string &pluginDir)
{
    DIR *dir = opendir(pluginDir.c_str());
    if (!dir)
        return;
    std::vector<std::string> files;
    while (struct dirent *e = readdir(dir)) {
        if (e->d_name[0] == '.')
            continue;
        std::string p = pluginDir + "/" + e->d_name;
        if (IsRegularFile(p) && EndsWithNoCase(p, ".so"))
            files.push_back(p);
    }
    closedir(dir);
    SortStrings(files);

    for (size_t i = 0; i < files.size(); i++) {
        void *handle = dlopen(files[i].c_str(), RTLD_NOW | RTLD_GLOBAL);
        if (!handle) {
            CleoLog("plugin: failed to load %s: %s", files[i].c_str(), dlerror());
            continue;
        }
        typedef int (*CleoPluginInitFn)(int apiVersion);
        CleoPluginInitFn initFn = (CleoPluginInitFn)dlsym(handle, "CleoPluginInit");
        if (initFn) {
            int ok = initFn(CLEO_PLUGIN_API_VERSION);
            CleoLog("plugin: %s CleoPluginInit() -> %d", files[i].c_str(), ok);
        } else {
            typedef void (*LegacyInitFn)(void);
            LegacyInitFn legacy = (LegacyInitFn)dlsym(handle, "InitializeASI");
            if (legacy) {
                legacy();
                CleoLog("plugin: %s InitializeASI() called", files[i].c_str());
            } else {
                CleoLog("plugin: %s loaded (no CleoPluginInit/InitializeASI)", files[i].c_str());
            }
        }
    }
}

bool LoadScriptBytes(const std::string &path, std::vector<uint8_t> &out)
{
    FILE *f = fopen(path.c_str(), "rb");
    if (!f)
        return false;
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (sz <= 0 || sz > 8 * 1024 * 1024) {
        fclose(f);
        return false;
    }
    out.resize((size_t)sz);
    size_t got = fread(&out[0], 1, (size_t)sz, f);
    fclose(f);
    return got == (size_t)sz;
}

void PrepareRunner(CleoScriptInstance &inst)
{
    inst.runner.Init();
    memset(inst.extendedLocals, 0, sizeof(inst.extendedLocals));
    memset(inst.runner.ScriptName, 0, sizeof(inst.runner.ScriptName));

    std::string baseName = inst.filename;
    size_t dot = baseName.rfind('.');
    if (dot != std::string::npos)
        baseName = baseName.substr(0, dot);
    for (size_t i = 0; i < baseName.size() && i < SCRIPT_TEXT_LABEL_LENGTH - 1; i++)
        inst.runner.ScriptName[i] = (Char)tolower((unsigned char)baseName[i]);

    inst.runner.BaseAddressOfThisScript = &inst.bytecode[0];
    inst.runner.PCPointer = &inst.bytecode[0];
    inst.runner.bActive = TRUE;
    inst.runner.IsThisAMissionScript = FALSE;
    inst.runner.bIsThisAStreamedScript = FALSE;
    inst.runner.bIsThisAMiniGameScript = FALSE;
    inst.runner.ScriptBrainType = -1;
    inst.runner.ActivateTime = 0;
    inst.runner.DeatharrestCheckEnabled = FALSE;
    inst.opcodesExecuted = 0;
    inst.lastUnsupportedOpcode = 0;
    PortCleoOpcodesResetForScript(&inst.runner);
}

void ScanAndLoadScriptsLocked()
{
    for (int i = 0; i < CLEO_MAX_SCRIPTS; i++) {
        g_scripts[i].used = false;
        g_scripts[i].bytecode.clear();
        g_scripts[i].status = CLEO_STATUS_IDLE;
    }
    g_scriptCount = 0;

    if (!g_cleoEnabled || g_cleoDir.empty())
        return;

    std::string confPath = g_cleoDir + "/mods.conf";
    DIR *dir = opendir(g_cleoDir.c_str());
    if (!dir)
        return;

    std::vector<std::string> names;
    while (struct dirent *e = readdir(dir)) {
        if (e->d_name[0] == '.')
            continue;
        std::string name = e->d_name;
        std::string full = g_cleoDir + "/" + name;
        if (!IsRegularFile(full))
            continue;
        if (EndsWithNoCase(name, ".cs") || EndsWithNoCase(name, ".csa") || EndsWithNoCase(name, ".csi"))
            names.push_back(name);
    }
    closedir(dir);
    SortStrings(names);

    for (size_t i = 0; i < names.size() && g_scriptCount < CLEO_MAX_SCRIPTS; i++) {
        const std::string &name = names[i];
        std::string full = g_cleoDir + "/" + name;

        CleoScriptInstance &inst = g_scripts[g_scriptCount];
        if (!LoadScriptBytes(full, inst.bytecode)) {
            CleoLog("script: failed to read %s", full.c_str());
            continue;
        }

        inst.used = true;
        inst.filename = name;
        inst.fullPath = full;
        if (EndsWithNoCase(name, ".csi"))
            inst.type = CLEO_TYPE_CSI;
        else if (EndsWithNoCase(name, ".csa"))
            inst.type = CLEO_TYPE_CSA;
        else
            inst.type = CLEO_TYPE_CS;

        inst.enabled = IsModEnabledInConf(confPath, name);
        if (!inst.enabled) {
            inst.status = CLEO_STATUS_DISABLED;
            inst.runner.bActive = FALSE;
        } else if (inst.type == CLEO_TYPE_CSI) {
            /* .csi scripts wait until invoked from the in-game Mod Menu */
            inst.status = CLEO_STATUS_IDLE;
            inst.runner.bActive = FALSE;
        } else {
            PrepareRunner(inst);
            inst.status = CLEO_STATUS_RUNNING;
        }
        g_scriptCount++;
        CleoLog("script: registered %s (%u bytes, %s)",
                name.c_str(), (unsigned)inst.bytecode.size(),
                inst.enabled ? (inst.type == CLEO_TYPE_CSI ? "ready/csi" : "auto-start") : "disabled");
    }
}

CleoScriptInstance *FindInstanceByRunner(const CRunningScript *runner)
{
    for (int i = 0; i < g_scriptCount; i++) {
        if (g_scripts[i].used && &g_scripts[i].runner == runner)
            return &g_scripts[i];
    }
    return NULL;
}

} /* namespace */

extern "C" void CleoLog(const char *fmt, ...)
{
    char buf[1024];
    va_list ap;
    va_start(ap, fmt);
    vsnprintf(buf, sizeof(buf), fmt, ap);
    va_end(ap);
    fprintf(stderr, "[CLEO] %s\n", buf);
}

extern "C" void PortCleoInitialise(void)
{
    pthread_mutex_lock(&g_cleoMutex);
    if (g_cleoInitialised) {
        pthread_mutex_unlock(&g_cleoMutex);
        return;
    }

    const char *envEnabled = getenv("GTASA_CLEO_ENABLED");
    if (envEnabled && strcmp(envEnabled, "0") == 0)
        g_cleoEnabled = false;
    else
        g_cleoEnabled = true;

    const char *dataDir = getenv("GTASA_DATA");
    if (!dataDir || !*dataDir)
        dataDir = ".";
    g_baseDir = dataDir;
    g_cleoDir = g_baseDir + "/cleo";

    EnsureDir(g_cleoDir);
    EnsureDir(g_cleoDir + "/cleo_text");
    EnsureDir(g_cleoDir + "/plugins");

    memset(g_sharedVars, 0, sizeof(g_sharedVars));
    g_fxtCount = 0;
    g_customOpcodeCount = 0;

    PortCleoOpcodesInit();

    if (g_cleoEnabled) {
        LoadFxtDirectory(g_cleoDir + "/cleo_text");
        LoadCleoPlugins(g_cleoDir + "/plugins");
        ScanAndLoadScriptsLocked();
    } else {
        CleoLog("runtime disabled by launcher setting");
    }

    g_cleoInitialised = true;
    CleoLog("initialised (dir=%s, scripts=%d, enabled=%d)",
            g_cleoDir.c_str(), g_scriptCount, g_cleoEnabled ? 1 : 0);
    pthread_mutex_unlock(&g_cleoMutex);
}

extern "C" void PortCleoShutdown(void)
{
    pthread_mutex_lock(&g_cleoMutex);
    for (int i = 0; i < g_scriptCount; i++) {
        g_scripts[i].runner.bActive = FALSE;
        g_scripts[i].bytecode.clear();
        g_scripts[i].used = false;
    }
    g_scriptCount = 0;
    g_cleoInitialised = false;
    pthread_mutex_unlock(&g_cleoMutex);
}

extern "C" void PortCleoOnScriptsInit(void)
{
    pthread_mutex_lock(&g_cleoMutex);
    if (g_cleoInitialised && g_cleoEnabled)
        ScanAndLoadScriptsLocked();
    pthread_mutex_unlock(&g_cleoMutex);
}

extern "C" void PortCleoTick(void)
{
    if (!g_cleoInitialised)
        return;

    /* Run trainer actions & continuous toggles on the main game thread */
    PortCleoTrainerTick();

    if (!g_cleoEnabled)
        return;

    pthread_mutex_lock(&g_cleoMutex);
    if (g_pendingReload) {
        g_pendingReload = false;
        ScanAndLoadScriptsLocked();
    }
    for (size_t i = 0; i < g_pendingInvokes.size(); i++) {
        int idx = g_pendingInvokes[i].index;
        int act = g_pendingInvokes[i].action;
        if (idx >= 0 && idx < g_scriptCount && g_scripts[idx].used && g_scripts[idx].enabled) {
            if (act == 1 && !g_scripts[idx].bytecode.empty()) {
                PrepareRunner(g_scripts[idx]);
                g_scripts[idx].status = CLEO_STATUS_RUNNING;
                CleoLog("invoked script: %s", g_scripts[idx].filename.c_str());
            } else if (act == 2) {
                g_scripts[idx].runner.bActive = FALSE;
                g_scripts[idx].status = CLEO_STATUS_STOPPED;
                CleoLog("stopped script: %s", g_scripts[idx].filename.c_str());
            }
        }
    }
    g_pendingInvokes.clear();
    pthread_mutex_unlock(&g_cleoMutex);

    /* Execute active CLEO scripts (up to a safe per-frame opcode budget to prevent infinite loops) */
    const uint32_t maxOpcodesPerFrame = 8192;
    for (int i = 0; i < g_scriptCount; i++) {
        CleoScriptInstance &inst = g_scripts[i];
        if (!inst.used || !inst.enabled || inst.status != CLEO_STATUS_RUNNING || !inst.runner.bActive)
            continue;
        if (inst.bytecode.empty())
            continue;

        if (CTimer::GetTimeInMilliseconds() < inst.runner.ActivateTime)
            continue;

        CTheScripts::ReinitialiseSwitchStatementData();

        const uint8_t *bufStart = &inst.bytecode[0];
        const uint8_t *bufEnd = bufStart + inst.bytecode.size();
        uint32_t frameOps = 0;

        while (inst.runner.bActive && inst.status == CLEO_STATUS_RUNNING) {
            if (inst.runner.PCPointer < bufStart || inst.runner.PCPointer >= bufEnd) {
                CleoLog("script %s PC out of bounds, halting safely", inst.filename.c_str());
                inst.runner.bActive = FALSE;
                inst.status = CLEO_STATUS_ERROR;
                break;
            }
            if (++frameOps > maxOpcodesPerFrame) {
                /* Yield until next frame to prevent freezing if a script forgot `wait` */
                break;
            }
            inst.opcodesExecuted++;
            if (inst.runner.ProcessOneCommand() != 0)
                break;
        }

        if (!inst.runner.bActive && inst.status == CLEO_STATUS_RUNNING)
            inst.status = CLEO_STATUS_STOPPED;
    }
}

extern "C" int8_t PortCleoProcessCommand(CRunningScript *script, int32_t opcode, uint8_t notFlag)
{
    uint16_t op = (uint16_t)(opcode & COMMAND_ID_MASK);

    /* 1. Check modular C plugins first */
    for (int i = 0; i < g_customOpcodeCount; i++) {
        if (g_customOpcodes[i].opcode == op && g_customOpcodes[i].handler) {
            CleoOpcodeResult r = g_customOpcodes[i].handler((CleoScriptHandle *)script, op);
            if (r == CLEO_OR_HALT) {
                script->bActive = FALSE;
                return 1;
            }
            return (r == CLEO_OR_WAIT) ? 1 : 0;
        }
    }

    /* 2. Built-in ARM64 CLEO opcode dispatcher */
    return PortCleoDispatchOpcode(script, op, notFlag);
}

extern "C" int32_t *PortCleoGetLocalVar(CRunningScript *script, uint32_t varIndex)
{
    CleoScriptInstance *inst = FindInstanceByRunner(script);
    if (inst) {
        if (varIndex >= CLEO_EXTENDED_LOCALS) {
            CleoLog("script %s accessed local var %u >= %d, clamping",
                    inst->filename.c_str(), varIndex, CLEO_EXTENDED_LOCALS);
            varIndex = CLEO_EXTENDED_LOCALS - 1;
        }
        return &inst->extendedLocals[varIndex];
    }
    return NULL;
}

extern "C" int PortCleoIsActiveScript(const CRunningScript *script)
{
    return FindInstanceByRunner(script) != NULL ? 1 : 0;
}

extern "C" void PortCleoMarkScriptError(CRunningScript *script, uint16_t opcode)
{
    CleoScriptInstance *inst = FindInstanceByRunner(script);
    if (inst) {
        inst->lastUnsupportedOpcode = opcode;
        inst->status = CLEO_STATUS_ERROR;
    }
    script->bActive = FALSE;
}

extern "C" const char *PortCleoGetBaseDir(void)
{
    return g_baseDir.c_str();
}

extern "C" const char *PortCleoGetCleoDir(void)
{
    return g_cleoDir.c_str();
}

extern "C" const char *PortCleoLookupFxt(const char *key)
{
    if (!key || !*key)
        return NULL;
    for (int i = 0; i < g_fxtCount; i++) {
        if (strcasecmp(g_fxtEntries[i].key, key) == 0)
            return g_fxtEntries[i].value.c_str();
    }
    return NULL;
}

extern "C" void PortCleoAddFxt(const char *key, const char *value)
{
    if (!key || !*key || !value)
        return;
    for (int i = 0; i < g_fxtCount; i++) {
        if (strcasecmp(g_fxtEntries[i].key, key) == 0) {
            g_fxtEntries[i].value = value;
            return;
        }
    }
    if (g_fxtCount < CLEO_MAX_FXT_ENTRIES) {
        snprintf(g_fxtEntries[g_fxtCount].key, sizeof(g_fxtEntries[g_fxtCount].key), "%s", key);
        g_fxtEntries[g_fxtCount].value = value;
        g_fxtCount++;
    }
}

extern "C" void PortCleoRemoveFxt(const char *key)
{
    if (!key || !*key)
        return;
    for (int i = 0; i < g_fxtCount; i++) {
        if (strcasecmp(g_fxtEntries[i].key, key) == 0) {
            g_fxtEntries[i] = g_fxtEntries[g_fxtCount - 1];
            g_fxtCount--;
            return;
        }
    }
}

extern "C" int PortCleoGetScriptCount(void)
{
    pthread_mutex_lock(&g_cleoMutex);
    int c = g_scriptCount;
    pthread_mutex_unlock(&g_cleoMutex);
    return c;
}

extern "C" int PortCleoGetScriptInfo(int index, CleoScriptInfo *outInfo)
{
    if (!outInfo)
        return 0;
    pthread_mutex_lock(&g_cleoMutex);
    if (index < 0 || index >= g_scriptCount || !g_scripts[index].used) {
        pthread_mutex_unlock(&g_cleoMutex);
        return 0;
    }
    const CleoScriptInstance &inst = g_scripts[index];
    memset(outInfo, 0, sizeof(*outInfo));
    snprintf(outInfo->name, sizeof(outInfo->name), "%s", inst.filename.c_str());
    outInfo->type = inst.type;
    outInfo->status = inst.status;
    outInfo->sizeBytes = (uint32_t)inst.bytecode.size();
    outInfo->opcodesExecuted = inst.opcodesExecuted;
    outInfo->lastUnsupportedOpcode = inst.lastUnsupportedOpcode;
    outInfo->enabled = inst.enabled ? 1 : 0;
    pthread_mutex_unlock(&g_cleoMutex);
    return 1;
}

extern "C" int PortCleoInvokeScript(int index)
{
    pthread_mutex_lock(&g_cleoMutex);
    PendingInvoke req;
    req.index = index;
    req.action = 1;
    g_pendingInvokes.push_back(req);
    pthread_mutex_unlock(&g_cleoMutex);
    return 1;
}

extern "C" int PortCleoStopScript(int index)
{
    pthread_mutex_lock(&g_cleoMutex);
    PendingInvoke req;
    req.index = index;
    req.action = 2;
    g_pendingInvokes.push_back(req);
    pthread_mutex_unlock(&g_cleoMutex);
    return 1;
}

extern "C" int PortCleoReloadAll(void)
{
    pthread_mutex_lock(&g_cleoMutex);
    g_pendingReload = true;
    pthread_mutex_unlock(&g_cleoMutex);
    return 1;
}

/* ---- Plugin C ABI implementation ---------------------------------------- */

extern "C" int CleoRegisterOpcode(uint16_t opcode, CleoOpcodeHandler handler)
{
    if (!handler || opcode < 0x0A8C || g_customOpcodeCount >= CLEO_MAX_CUSTOM_OPCODES)
        return 0;
    for (int i = 0; i < g_customOpcodeCount; i++) {
        if (g_customOpcodes[i].opcode == opcode) {
            g_customOpcodes[i].handler = handler;
            return 1;
        }
    }
    g_customOpcodes[g_customOpcodeCount].opcode = opcode;
    g_customOpcodes[g_customOpcodeCount].handler = handler;
    g_customOpcodeCount++;
    return 1;
}

extern "C" void CleoCollectParams(CleoScriptHandle *script, int count)
{
    if (script && count > 0)
        ((CRunningScript *)script)->CollectParameters((Int16)count);
}

extern "C" void CleoStoreParams(CleoScriptHandle *script, int count)
{
    if (script && count > 0)
        ((CRunningScript *)script)->StoreParameters((Int16)count);
}

extern "C" int32_t CleoGetIntParam(int index)
{
    if (index < 0 || index >= NUM_SCRIPT_PARAMS)
        return 0;
    return ScriptParams[index];
}

extern "C" void CleoSetIntParam(int index, int32_t value)
{
    if (index >= 0 && index < NUM_SCRIPT_PARAMS)
        ScriptParams[index] = value;
}

extern "C" float CleoGetFloatParam(int index)
{
    if (index < 0 || index >= NUM_SCRIPT_PARAMS)
        return 0.0f;
    float f = 0.0f;
    memcpy(&f, &ScriptParams[index], sizeof(f));
    return f;
}

extern "C" void CleoSetFloatParam(int index, float value)
{
    if (index >= 0 && index < NUM_SCRIPT_PARAMS)
        memcpy(&ScriptParams[index], &value, sizeof(value));
}

extern "C" void CleoReadStringParam(CleoScriptHandle *script, char *out, int maxLen)
{
    if (!script || !out || maxLen <= 0)
        return;
    ((CRunningScript *)script)->ReadTextLabelFromScript(out, (UInt8)(maxLen > 127 ? 127 : maxLen));
    out[maxLen - 1] = 0;
}

extern "C" void CleoUpdateCompareFlag(CleoScriptHandle *script, int flag)
{
    if (script)
        ((CRunningScript *)script)->UpdateCompareFlag(flag ? TRUE : FALSE);
}

extern "C" int32_t *CleoGetLocalVarPtr(CleoScriptHandle *script, uint32_t index)
{
    if (!script)
        return NULL;
    return ((CRunningScript *)script)->GetPointerToLocalVariable(index);
}

extern "C" void CleoSetSharedVar(int index, int32_t value)
{
    if (index >= 0 && index < CLEO_SHARED_VARS)
        g_sharedVars[index] = value;
}

extern "C" int32_t CleoGetSharedVar(int index)
{
    if (index >= 0 && index < CLEO_SHARED_VARS)
        return g_sharedVars[index];
    return 0;
}
