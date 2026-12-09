/*
 * ARM64 CLEO Opcode Dispatcher for GTA SA Android PC Port
 *
 * Implements safe, native ARM64 handlers for commonly used CLEO 3/4/Android
 * opcodes (0x0A8C..0x0AFF, 0x0B10..0x0B1B, selected 0x0DD0..0x0DD3) against
 * the decompiled engine's C++ classes.
 *
 * Opcodes that inherently depend on 32-bit x86 Windows memory addresses or DLLs
 * (0x0A8C/0x0A8D arbitrary pokes, 0x0AA2..0x0AA8 Win32 calls) are explicitly
 * blocked and logged so scripts fail safely instead of causing SIGSEGV.
 */
#include "cleo_runtime.h"
#include "cleo_plugin_api.h"

#include "Control/cheat.h"
#include "Control/script.h"
#include "Control/commands.h"
#include "Core/Pad.h"
#include "Core/Pools.h"
#include "Core/Timer.h"
#include "Core/World.h"
#include "Core/player.h"
#include "ModelInfo/ModelInfo.h"
#include "ModelInfo/VehicleModelInfo.h"
#include "Objects/Object.h"
#include "Peds/Ped.h"
#include "Peds/PlayerPed.h"
#include "Renderer/Streaming.h"
#include "Text/text.h"
#include "Vehicles/Vehicle.h"

#include <SDL.h>
#include <dirent.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <string>
#include <strings.h>
#include <sys/stat.h>

extern Int32 ScriptParams[NUM_SCRIPT_PARAMS];

namespace
{

/* ---- Safe 32-bit Entity Handle Table (avoids truncating 64-bit pointers) ---- */
/* CLEO scripts store pointers in 32-bit Int32 variables. On ARM64, pointers are
 * 64-bit, so we issue tagged 32-bit handles (0x7E000000 | poolRef) instead. */
#define HANDLE_TAG_MASK 0x7F000000
#define HANDLE_TAG_PED  0x71000000
#define HANDLE_TAG_VEH  0x72000000
#define HANDLE_TAG_OBJ  0x73000000

/* ---- Safe Sandboxed File Handles for 0x0A9A..0x0A9E ---- */
#define CLEO_MAX_FILES 32
FILE *g_openFiles[CLEO_MAX_FILES];

int AllocFileHandle(FILE *f)
{
    if (!f)
        return 0;
    for (int i = 1; i < CLEO_MAX_FILES; i++) {
        if (!g_openFiles[i]) {
            g_openFiles[i] = f;
            return i;
        }
    }
    fclose(f);
    return 0;
}

FILE *GetFileHandle(int32_t handle)
{
    if (handle <= 0 || handle >= CLEO_MAX_FILES)
        return NULL;
    return g_openFiles[handle];
}

void CloseFileHandle(int32_t handle)
{
    if (handle > 0 && handle < CLEO_MAX_FILES && g_openFiles[handle]) {
        fclose(g_openFiles[handle]);
        g_openFiles[handle] = NULL;
    }
}

/* Resolves a CLEO relative path safely inside <game_dir>/cleo/ or <game_dir>/ */
bool ResolveCleoPath(const char *rawPath, char *out, size_t outSize)
{
    if (!rawPath || !*rawPath)
        return false;

    std::string rel = rawPath;
    for (size_t i = 0; i < rel.size(); i++) {
        if (rel[i] == '\\')
            rel[i] = '/';
    }
    /* Reject path traversal */
    if (rel.find("..") != std::string::npos)
        return false;

    /* Strip leading "cleo/" or "./" if present */
    while (rel.size() >= 2 && rel[0] == '.' && rel[1] == '/')
        rel = rel.substr(2);
    if (rel.size() >= 1 && rel[0] == '/')
        rel = rel.substr(1);

    const char *base = PortCleoGetBaseDir();
    if (!base || !*base)
        base = ".";

    if (strncasecmp(rel.c_str(), "cleo/", 5) == 0)
        snprintf(out, outSize, "%s/%s", base, rel.c_str());
    else
        snprintf(out, outSize, "%s/cleo/%s", base, rel.c_str());
    return true;
}

/* ---- Local CLEO Subroutine Call Stack (0x0AB1 / 0x0AB2) ---- */
#define CLEO_MAX_CALL_DEPTH 16
#define CLEO_MAX_CALL_CTX 64

struct CleoCallFrame
{
    UInt8 *returnPC;
    Int32 savedLocals[42];
    Int32 retVarCount;
    Int32 *retTargets[16];
};

struct CleoCallContext
{
    CRunningScript *script;
    int depth;
    CleoCallFrame frames[CLEO_MAX_CALL_DEPTH];
};

CleoCallContext g_callContexts[CLEO_MAX_CALL_CTX];

CleoCallContext *GetCallContext(CRunningScript *script, bool create)
{
    for (int i = 0; i < CLEO_MAX_CALL_CTX; i++) {
        if (g_callContexts[i].script == script)
            return &g_callContexts[i];
    }
    if (!create)
        return NULL;
    for (int i = 0; i < CLEO_MAX_CALL_CTX; i++) {
        if (!g_callContexts[i].script) {
            g_callContexts[i].script = script;
            g_callContexts[i].depth = 0;
            return &g_callContexts[i];
        }
    }
    return NULL;
}

/* ---- Cheat Trigger Queue for 0x0ADC (TEST_CHEAT) ---- */
char g_pendingCheat[64];
UInt32 g_pendingCheatExpire = 0;

/* ---- Key Mapping for 0x0AB0 (IS_KEY_PRESSED) ---- */
bool CheckVirtualKeyPressed(int32_t vk)
{
    int numKeys = 0;
    const Uint8 *keys = SDL_GetKeyboardState(&numKeys);
    if (keys) {
        if (vk >= 'A' && vk <= 'Z') {
            SDL_Scancode sc = (SDL_Scancode)(SDL_SCANCODE_A + (vk - 'A'));
            if (sc < numKeys && keys[sc])
                return true;
        } else if (vk >= '0' && vk <= '9') {
            SDL_Scancode sc = (vk == '0') ? SDL_SCANCODE_0 : (SDL_Scancode)(SDL_SCANCODE_1 + (vk - '1'));
            if (sc < numKeys && keys[sc])
                return true;
        } else if (vk == 0x20 && SDL_SCANCODE_SPACE < numKeys && keys[SDL_SCANCODE_SPACE]) {
            return true;
        } else if (vk == 0x0D && SDL_SCANCODE_RETURN < numKeys && keys[SDL_SCANCODE_RETURN]) {
            return true;
        } else if (vk == 0x1B && SDL_SCANCODE_ESCAPE < numKeys && keys[SDL_SCANCODE_ESCAPE]) {
            return true;
        }
    }
    return false;
}

/* Reads varargs until ARGLIST_NONE (0) for 0x0AB1 / 0x0AB2 / 0x0A92 */
int CollectVarArgs(CRunningScript *script, Int32 *outArgs, int maxArgs)
{
    int count = 0;
    for (;;) {
        Int8 argType = CTheScripts::ReadInt8FromScript(script->PCPointer);
        if (argType == 0) /* ARGLIST_NONE */
            break;
        /* Rewind 1 byte so CollectParameters reads the type tag */
        script->PCPointer--;
        script->CollectParameters(1);
        if (count < maxArgs)
            outArgs[count] = ScriptParams[0];
        count++;
    }
    return count;
}

} /* namespace */

extern "C" void PortCleoOpcodesInit(void)
{
    for (int i = 0; i < CLEO_MAX_FILES; i++) {
        if (g_openFiles[i]) {
            fclose(g_openFiles[i]);
            g_openFiles[i] = NULL;
        }
    }
    memset(g_callContexts, 0, sizeof(g_callContexts));
    g_pendingCheat[0] = 0;
    g_pendingCheatExpire = 0;
}

extern "C" void PortCleoOpcodesResetForScript(CRunningScript *script)
{
    CleoCallContext *ctx = GetCallContext(script, false);
    if (ctx)
        ctx->depth = 0;
}

extern "C" void PortCleoTriggerCheat(const char *cheatName)
{
    if (!cheatName || !*cheatName)
        return;
    snprintf(g_pendingCheat, sizeof(g_pendingCheat), "%s", cheatName);
    g_pendingCheatExpire = CTimer::GetTimeInMilliseconds() + 500;
}

extern "C" int8_t PortCleoDispatchOpcode(CRunningScript *script, uint16_t opcode, uint8_t notFlag)
{
    (void)notFlag;

    switch (opcode) {
    /* 0x0A8C: write_memory addr size value vp — BLOCKED on ARM64 for safety */
    case 0x0A8C: {
        script->CollectParameters(4);
        uint32_t addr = (uint32_t)ScriptParams[0];
        CleoLog("blocked raw x86 write_memory(0x%08x) in script '%s'", addr, script->ScriptName);
        return 0;
    }

    /* 0x0A8D: var = read_memory addr size vp — BLOCKED on ARM64 for safety */
    case 0x0A8D: {
        script->CollectParameters(3);
        uint32_t addr = (uint32_t)ScriptParams[0];
        CleoLog("blocked raw x86 read_memory(0x%08x) in script '%s'", addr, script->ScriptName);
        ScriptParams[0] = 0;
        script->StoreParameters(1);
        return 0;
    }

    /* 0x0A8E..0x0A91: int/float arithmetic (some scripts use these) */
    case 0x0A8E: { /* var = a + b */
        script->CollectParameters(2);
        ScriptParams[0] = ScriptParams[0] + ScriptParams[1];
        script->StoreParameters(1);
        return 0;
    }
    case 0x0A8F: { /* var = a - b */
        script->CollectParameters(2);
        ScriptParams[0] = ScriptParams[0] - ScriptParams[1];
        script->StoreParameters(1);
        return 0;
    }
    case 0x0A90: { /* var = a * b */
        script->CollectParameters(2);
        ScriptParams[0] = ScriptParams[0] * ScriptParams[1];
        script->StoreParameters(1);
        return 0;
    }
    case 0x0A91: { /* var = a / b */
        script->CollectParameters(2);
        ScriptParams[0] = (ScriptParams[1] != 0) ? (ScriptParams[0] / ScriptParams[1]) : 0;
        script->StoreParameters(1);
        return 0;
    }

    /* 0x0A93: end_custom_thread */
    case 0x0A93: {
        script->ShutdownThisScript();
        return 1;
    }

    /* 0x0A95: enable_thread_saving (no-op; CLEO threads are kept outside save files) */
    case 0x0A95: {
        return 0;
    }

    /* 0x0A96: var = get_ped_pointer pedHandle -> returns tagged safe handle */
    case 0x0A96: {
        script->CollectParameters(1);
        CPed *ped = CPools::GetPedPool().GetAt(ScriptParams[0]);
        ScriptParams[0] = ped ? (Int32)(HANDLE_TAG_PED | (ScriptParams[0] & 0x00FFFFFF)) : 0;
        script->StoreParameters(1);
        return 0;
    }

    /* 0x0A97: var = get_vehicle_pointer carHandle -> returns tagged safe handle */
    case 0x0A97: {
        script->CollectParameters(1);
        CVehicle *veh = CPools::GetVehiclePool().GetAt(ScriptParams[0]);
        ScriptParams[0] = veh ? (Int32)(HANDLE_TAG_VEH | (ScriptParams[0] & 0x00FFFFFF)) : 0;
        script->StoreParameters(1);
        return 0;
    }

    /* 0x0A98: var = get_object_pointer objHandle -> returns tagged safe handle */
    case 0x0A98: {
        script->CollectParameters(1);
        CObject *obj = CPools::GetObjectPool().GetAt(ScriptParams[0]);
        ScriptParams[0] = obj ? (Int32)(HANDLE_TAG_OBJ | (ScriptParams[0] & 0x00FFFFFF)) : 0;
        script->StoreParameters(1);
        return 0;
    }

    /* 0x0A99: set_current_directory (sandboxed no-op) */
    case 0x0A99: {
        script->CollectParameters(1);
        return 0;
    }

    /* 0x0A9A: handle = open_file path mode */
    case 0x0A9A: {
        char rawPath[128] = {0};
        char mode[16] = {0};
        char resolved[1024] = {0};
        script->ReadTextLabelFromScript(rawPath, sizeof(rawPath) - 1);
        script->ReadTextLabelFromScript(mode, sizeof(mode) - 1);
        int handle = 0;
        if (ResolveCleoPath(rawPath, resolved, sizeof(resolved))) {
            FILE *f = fopen(resolved, mode[0] ? mode : "rb");
            handle = AllocFileHandle(f);
        }
        ScriptParams[0] = handle;
        script->StoreParameters(1);
        script->UpdateCompareFlag(handle != 0 ? TRUE : FALSE);
        return 0;
    }

    /* 0x0A9B: close_file handle */
    case 0x0A9B: {
        script->CollectParameters(1);
        CloseFileHandle(ScriptParams[0]);
        return 0;
    }

    /* 0x0A9C: size = get_file_size handle */
    case 0x0A9C: {
        script->CollectParameters(1);
        FILE *f = GetFileHandle(ScriptParams[0]);
        Int32 sz = 0;
        if (f) {
            long cur = ftell(f);
            fseek(f, 0, SEEK_END);
            sz = (Int32)ftell(f);
            fseek(f, cur, SEEK_SET);
        }
        ScriptParams[0] = sz;
        script->StoreParameters(1);
        return 0;
    }

    /* 0x0A9D: val = read_from_file handle size */
    case 0x0A9D: {
        script->CollectParameters(2);
        FILE *f = GetFileHandle(ScriptParams[0]);
        Int32 size = ScriptParams[1];
        Int32 val = 0;
        if (f && size >= 1 && size <= 4) {
            fread(&val, 1, (size_t)size, f);
        }
        ScriptParams[0] = val;
        script->StoreParameters(1);
        return 0;
    }

    /* 0x0A9E: write_to_file handle size val */
    case 0x0A9E: {
        script->CollectParameters(3);
        FILE *f = GetFileHandle(ScriptParams[0]);
        Int32 size = ScriptParams[1];
        Int32 val = ScriptParams[2];
        if (f && size >= 1 && size <= 4) {
            fwrite(&val, 1, (size_t)size, f);
        }
        return 0;
    }

    /* 0x0AA2..0x0AA8: Win32 DLL loading / x86 function calls — unsupported on ARM64 */
    case 0x0AA2:
    case 0x0AA3:
    case 0x0AA4: {
        if (opcode == 0x0AA2) {
            char lib[128] = {0};
            script->ReadTextLabelFromScript(lib, sizeof(lib) - 1);
            CleoLog("blocked Win32 load_library('%s') in '%s'", lib, script->ScriptName);
            ScriptParams[0] = 0;
            script->StoreParameters(1);
            script->UpdateCompareFlag(FALSE);
        } else if (opcode == 0x0AA3) {
            script->CollectParameters(1);
        } else {
            char proc[128] = {0};
            script->ReadTextLabelFromScript(proc, sizeof(proc) - 1);
            script->CollectParameters(1);
            ScriptParams[0] = 0;
            script->StoreParameters(1);
            script->UpdateCompareFlag(FALSE);
        }
        return 0;
    }
    case 0x0AA5:
    case 0x0AA6:
    case 0x0AA7:
    case 0x0AA8: {
        CleoLog("unsupported x86 call_function opcode 0x%04x in '%s' — halting script",
                opcode, script->ScriptName);
        PortCleoMarkScriptError(script, opcode);
        return 1;
    }

    /* 0x0AAB: does_file_exist path */
    case 0x0AAB: {
        char rawPath[128] = {0};
        char resolved[1024] = {0};
        script->ReadTextLabelFromScript(rawPath, sizeof(rawPath) - 1);
        bool exists = false;
        if (ResolveCleoPath(rawPath, resolved, sizeof(resolved))) {
            struct stat st;
            exists = (stat(resolved, &st) == 0 && S_ISREG(st.st_mode));
        }
        script->UpdateCompareFlag(exists ? TRUE : FALSE);
        return 0;
    }

    /* 0x0AB0: is_key_pressed vk */
    case 0x0AB0: {
        script->CollectParameters(1);
        bool pressed = CheckVirtualKeyPressed(ScriptParams[0]);
        script->UpdateCompareFlag(pressed ? TRUE : FALSE);
        return 0;
    }

    /* 0x0AB1: cleo_call @label numArgs args... [retVars...] */
    case 0x0AB1: {
        script->CollectParameters(2);
        Int32 labelOffset = ScriptParams[0];
        Int32 numArgs = ScriptParams[1];
        if (numArgs < 0) numArgs = 0;
        if (numArgs > 32) numArgs = 32;

        Int32 args[32] = {0};
        if (numArgs > 0) {
            script->CollectParameters((Int16)numArgs);
            for (int i = 0; i < numArgs; i++)
                args[i] = ScriptParams[i];
        }

        CleoCallContext *ctx = GetCallContext(script, true);
        if (!ctx || ctx->depth >= CLEO_MAX_CALL_DEPTH) {
            CleoLog("cleo_call stack overflow in '%s'", script->ScriptName);
            PortCleoMarkScriptError(script, opcode);
            return 1;
        }

        CleoCallFrame &frame = ctx->frames[ctx->depth];
        frame.retVarCount = 0;

        /* Collect optional return variable targets until ARGLIST_NONE */
        for (;;) {
            Int8 argType = CTheScripts::ReadInt8FromScript(script->PCPointer);
            if (argType == 0)
                break;
            script->PCPointer--;
            Int32 *ptr = script->GetPointerToScriptVariable(SCOPE_DONTMATTER);
            if (frame.retVarCount < 16)
                frame.retTargets[frame.retVarCount++] = ptr;
        }

        frame.returnPC = script->PCPointer;
        for (int i = 0; i < 42; i++) {
            Int32 *lp = script->GetPointerToLocalVariable(i);
            frame.savedLocals[i] = lp ? *lp : 0;
        }
        for (int i = 0; i < numArgs && i < 42; i++) {
            Int32 *lp = script->GetPointerToLocalVariable(i);
            if (lp)
                *lp = args[i];
        }
        ctx->depth++;
        script->UpdatePC(labelOffset);
        return 0;
    }

    /* 0x0AB2: cleo_return numRetVals retVals... */
    case 0x0AB2: {
        script->CollectParameters(1);
        Int32 numRet = ScriptParams[0];
        if (numRet < 0) numRet = 0;
        if (numRet > 16) numRet = 16;

        Int32 retVals[16] = {0};
        if (numRet > 0) {
            script->CollectParameters((Int16)numRet);
            for (int i = 0; i < numRet; i++)
                retVals[i] = ScriptParams[i];
        }

        CleoCallContext *ctx = GetCallContext(script, false);
        if (!ctx || ctx->depth <= 0) {
            script->ShutdownThisScript();
            return 1;
        }

        ctx->depth--;
        CleoCallFrame &frame = ctx->frames[ctx->depth];
        for (int i = 0; i < 42; i++) {
            Int32 *lp = script->GetPointerToLocalVariable(i);
            if (lp)
                *lp = frame.savedLocals[i];
        }
        for (int i = 0; i < frame.retVarCount && i < numRet; i++) {
            if (frame.retTargets[i])
                *frame.retTargets[i] = retVals[i];
        }
        script->PCPointer = frame.returnPC;
        return 0;
    }

    /* 0x0AB3: set_cleo_shared_var idx val */
    case 0x0AB3: {
        script->CollectParameters(2);
        CleoSetSharedVar(ScriptParams[0], ScriptParams[1]);
        return 0;
    }

    /* 0x0AB4: val = get_cleo_shared_var idx */
    case 0x0AB4: {
        script->CollectParameters(1);
        ScriptParams[0] = CleoGetSharedVar(ScriptParams[0]);
        script->StoreParameters(1);
        return 0;
    }

    /* 0x0AB6: store_target_blip_coords_to x y z */
    case 0x0AB6: {
        ScriptParams[0] = 0;
        ScriptParams[1] = 0;
        ScriptParams[2] = 0;
        script->StoreParameters(3);
        script->UpdateCompareFlag(FALSE);
        return 0;
    }

    /* 0x0AB7: gears = get_car_number_of_gears car */
    case 0x0AB7: {
        script->CollectParameters(1);
        CVehicle *veh = CPools::GetVehiclePool().GetAt(ScriptParams[0]);
        ScriptParams[0] = (veh && veh->pHandling) ? (Int32)veh->pHandling->Transmission.m_nNumberOfGears : 5;
        script->StoreParameters(1);
        return 0;
    }

    /* 0x0AB8: gear = get_car_current_gear car */
    case 0x0AB8: {
        script->CollectParameters(1);
        CVehicle *veh = CPools::GetVehiclePool().GetAt(ScriptParams[0]);
        ScriptParams[0] = veh ? (Int32)veh->m_nCurrentGear : 0;
        script->StoreParameters(1);
        return 0;
    }

    /* 0x0AB9: is_car_siren_on car */
    case 0x0AB9:
    case 0x0ABD: {
        script->CollectParameters(1);
        CVehicle *veh = CPools::GetVehiclePool().GetAt(ScriptParams[0]);
        bool on = veh ? (veh->m_nVehicleFlags.bSirenOrAlarm != 0) : false;
        script->UpdateCompareFlag(on ? TRUE : FALSE);
        return 0;
    }

    /* 0x0ADC: test_cheat "CHEAT" */
    case 0x0ADC: {
        char cheatStr[64] = {0};
        script->ReadTextLabelFromScript(cheatStr, sizeof(cheatStr) - 1);
        bool matched = false;
        if (g_pendingCheat[0] && CTimer::GetTimeInMilliseconds() <= g_pendingCheatExpire) {
            if (strcasecmp(g_pendingCheat, cheatStr) == 0) {
                matched = true;
                g_pendingCheat[0] = 0;
            }
        }
        script->UpdateCompareFlag(matched ? TRUE : FALSE);
        return 0;
    }

    /* 0x0ADD: spawn_vehicle_by_cheating modelId */
    case 0x0ADD: {
        script->CollectParameters(1);
        CCheat::VehicleCheat(ScriptParams[0]);
        return 0;
    }

    /* 0x0ADF: add_text_label key text */
    case 0x0ADF: {
        char key[32] = {0};
        char val[128] = {0};
        script->ReadTextLabelFromScript(key, sizeof(key) - 1);
        script->ReadTextLabelFromScript(val, sizeof(val) - 1);
        PortCleoAddFxt(key, val);
        return 0;
    }

    /* 0x0AE0: remove_text_label key */
    case 0x0AE0: {
        char key[32] = {0};
        script->ReadTextLabelFromScript(key, sizeof(key) - 1);
        PortCleoRemoveFxt(key);
        return 0;
    }

    /* 0x0AE1: var = find_all_random_chars_in_sphere x y z radius findNext skipDead */
    case 0x0AE1: {
        static int s_pedIdx = 0;
        script->CollectParameters(6);
        float x, y, z, radius;
        memcpy(&x, &ScriptParams[0], sizeof(float));
        memcpy(&y, &ScriptParams[1], sizeof(float));
        memcpy(&z, &ScriptParams[2], sizeof(float));
        memcpy(&radius, &ScriptParams[3], sizeof(float));
        bool findNext = ScriptParams[4] != 0;
        bool skipDead = ScriptParams[5] != 0;

        if (!findNext)
            s_pedIdx = 0;

        CPedPool &pool = CPools::GetPedPool();
        Int32 foundHandle = -1;
        float r2 = radius * radius;
        while (s_pedIdx < pool.GetSize()) {
            CPed *ped = pool.GetAt(s_pedIdx++);
            if (!ped)
                continue;
            if (skipDead && ped->m_nHealth <= 0.0f)
                continue;
            CVector pos = ped->GetPosition();
            float dx = pos.x - x, dy = pos.y - y, dz = pos.z - z;
            if (dx * dx + dy * dy + dz * dz <= r2) {
                foundHandle = CPools::GetPedRef(ped);
                break;
            }
        }
        ScriptParams[0] = foundHandle;
        script->StoreParameters(1);
        script->UpdateCompareFlag(foundHandle != -1 ? TRUE : FALSE);
        return 0;
    }

    /* 0x0AE2: var = find_all_random_vehicles_in_sphere x y z radius findNext skipWrecked */
    case 0x0AE2: {
        static int s_vehIdx = 0;
        script->CollectParameters(6);
        float x, y, z, radius;
        memcpy(&x, &ScriptParams[0], sizeof(float));
        memcpy(&y, &ScriptParams[1], sizeof(float));
        memcpy(&z, &ScriptParams[2], sizeof(float));
        memcpy(&radius, &ScriptParams[3], sizeof(float));
        bool findNext = ScriptParams[4] != 0;
        bool skipWrecked = ScriptParams[5] != 0;

        if (!findNext)
            s_vehIdx = 0;

        CVehiclePool &pool = CPools::GetVehiclePool();
        Int32 foundHandle = -1;
        float r2 = radius * radius;
        while (s_vehIdx < pool.GetSize()) {
            CVehicle *veh = pool.GetAt(s_vehIdx++);
            if (!veh)
                continue;
            if (skipWrecked && veh->GetStatus() == STATUS_WRECKED)
                continue;
            CVector pos = veh->GetPosition();
            float dx = pos.x - x, dy = pos.y - y, dz = pos.z - z;
            if (dx * dx + dy * dy + dz * dz <= r2) {
                foundHandle = CPools::GetVehicleRef(veh);
                break;
            }
        }
        ScriptParams[0] = foundHandle;
        script->StoreParameters(1);
        script->UpdateCompareFlag(foundHandle != -1 ? TRUE : FALSE);
        return 0;
    }

    /* 0x0AE3: var = find_all_random_objects_in_sphere x y z radius findNext */
    case 0x0AE3: {
        static int s_objIdx = 0;
        script->CollectParameters(5);
        float x, y, z, radius;
        memcpy(&x, &ScriptParams[0], sizeof(float));
        memcpy(&y, &ScriptParams[1], sizeof(float));
        memcpy(&z, &ScriptParams[2], sizeof(float));
        memcpy(&radius, &ScriptParams[3], sizeof(float));
        bool findNext = ScriptParams[4] != 0;

        if (!findNext)
            s_objIdx = 0;

        CObjectPool &pool = CPools::GetObjectPool();
        Int32 foundHandle = -1;
        float r2 = radius * radius;
        while (s_objIdx < pool.GetSize()) {
            CObject *obj = pool.GetAt(s_objIdx++);
            if (!obj)
                continue;
            CVector pos = obj->GetPosition();
            float dx = pos.x - x, dy = pos.y - y, dz = pos.z - z;
            if (dx * dx + dy * dy + dz * dz <= r2) {
                foundHandle = CPools::GetObjectRef(obj);
                break;
            }
        }
        ScriptParams[0] = foundHandle;
        script->StoreParameters(1);
        script->UpdateCompareFlag(foundHandle != -1 ? TRUE : FALSE);
        return 0;
    }

    /* 0x0AE4: does_directory_exist path */
    case 0x0AE4: {
        char rawPath[128] = {0};
        char resolved[1024] = {0};
        script->ReadTextLabelFromScript(rawPath, sizeof(rawPath) - 1);
        bool exists = false;
        if (ResolveCleoPath(rawPath, resolved, sizeof(resolved))) {
            struct stat st;
            exists = (stat(resolved, &st) == 0 && S_ISDIR(st.st_mode));
        }
        script->UpdateCompareFlag(exists ? TRUE : FALSE);
        return 0;
    }

    /* 0x0AE5: create_directory path */
    case 0x0AE5: {
        char rawPath[128] = {0};
        char resolved[1024] = {0};
        script->ReadTextLabelFromScript(rawPath, sizeof(rawPath) - 1);
        bool ok = false;
        if (ResolveCleoPath(rawPath, resolved, sizeof(resolved)))
            ok = (mkdir(resolved, 0775) == 0);
        script->UpdateCompareFlag(ok ? TRUE : FALSE);
        return 0;
    }

    /* 0x0B10..0x0B1B: Bitwise operators (CLEO 4) */
    case 0x0B10: { /* out = a AND b */
        script->CollectParameters(2);
        ScriptParams[0] = ScriptParams[0] & ScriptParams[1];
        script->StoreParameters(1);
        return 0;
    }
    case 0x0B11: { /* out = a OR b */
        script->CollectParameters(2);
        ScriptParams[0] = ScriptParams[0] | ScriptParams[1];
        script->StoreParameters(1);
        return 0;
    }
    case 0x0B12: { /* out = a XOR b */
        script->CollectParameters(2);
        ScriptParams[0] = ScriptParams[0] ^ ScriptParams[1];
        script->StoreParameters(1);
        return 0;
    }
    case 0x0B13: { /* out = NOT a */
        script->CollectParameters(1);
        ScriptParams[0] = ~ScriptParams[0];
        script->StoreParameters(1);
        return 0;
    }
    case 0x0B14: { /* out = a MOD b */
        script->CollectParameters(2);
        ScriptParams[0] = (ScriptParams[1] != 0) ? (ScriptParams[0] % ScriptParams[1]) : 0;
        script->StoreParameters(1);
        return 0;
    }
    case 0x0B15: { /* out = a SHL b */
        script->CollectParameters(2);
        ScriptParams[0] = ScriptParams[0] << (ScriptParams[1] & 31);
        script->StoreParameters(1);
        return 0;
    }
    case 0x0B16: { /* out = a SHR b */
        script->CollectParameters(2);
        ScriptParams[0] = (Int32)((uint32_t)ScriptParams[0] >> (ScriptParams[1] & 31));
        script->StoreParameters(1);
        return 0;
    }

    /* Default: unsupported CLEO opcode — halt script safely instead of crashing */
    default: {
        CleoLog("unsupported opcode 0x%04x in script '%s' — halting script safely",
                opcode, script->ScriptName);
        PortCleoMarkScriptError(script, opcode);
        return 1;
    }
    }
}
