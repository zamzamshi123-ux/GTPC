/*
 * Native CLEO-Compatible Runtime & In-Game Trainer Interface
 *
 * Bridges the decompiled GTA San Andreas engine (CRunningScript, CTheScripts,
 * CCheat, CPools, CWorld) with external Android Mod Manager & In-Game Mod Menu.
 */
#pragma once

#include <stdint.h>

#ifdef __cplusplus
class CRunningScript;
#else
typedef struct CRunningScript CRunningScript;
#endif

#ifdef __cplusplus
extern "C" {
#endif

typedef enum CleoScriptType
{
    CLEO_TYPE_CS  = 0,  /* PC CLEO auto-start script (.cs) */
    CLEO_TYPE_CSA = 1,  /* CLEO Android auto-start script (.csa) */
    CLEO_TYPE_CSI = 2   /* CLEO Android menu-invoked script (.csi) */
} CleoScriptType;

typedef enum CleoScriptStatus
{
    CLEO_STATUS_IDLE     = 0,
    CLEO_STATUS_RUNNING  = 1,
    CLEO_STATUS_STOPPED  = 2,
    CLEO_STATUS_DISABLED = 3,
    CLEO_STATUS_ERROR    = 4
} CleoScriptStatus;

typedef struct CleoScriptInfo
{
    char name[64];
    CleoScriptType type;
    CleoScriptStatus status;
    uint32_t sizeBytes;
    uint32_t opcodesExecuted;
    uint16_t lastUnsupportedOpcode;
    int enabled;
} CleoScriptInfo;

/* Lifecycle hooks called by the port/engine */
void PortCleoInitialise(void);
void CleoLog(const char *fmt, ...);
void PortCleoShutdown(void);
void PortCleoOnScriptsInit(void);
void PortCleoTick(void);

/* Called from CRunningScript::ProcessOneCommand when opcode >= 2700 (0x0A8C) */
int8_t PortCleoProcessCommand(CRunningScript *script, int32_t opcode, uint8_t notFlag);

/* Extended local variable support (42 locals for .csa/.csi compatibility) */
int32_t *PortCleoGetLocalVar(CRunningScript *script, uint32_t varIndex);

/* Custom .fxt text lookup fallback */
const char *PortCleoLookupFxt(const char *key);
void PortCleoAddFxt(const char *key, const char *value);
void PortCleoRemoveFxt(const char *key);

/* Script management & .csi invocation (thread-safe for JNI UI thread) */
int PortCleoGetScriptCount(void);
int PortCleoGetScriptInfo(int index, CleoScriptInfo *outInfo);
int PortCleoInvokeScript(int index);
int PortCleoStopScript(int index);
int PortCleoReloadAll(void);

/* Cheat trigger queue for 0x0ADC (TEST_CHEAT) on Android */
void PortCleoTriggerCheat(const char *cheatName);

/* Native Trainer Actions (queued from UI thread, executed safely on game thread) */
typedef enum CleoTrainerAction
{
    TRAINER_HEALTH_ARMOR_MONEY = 1,
    TRAINER_TOGGLE_GOD_MODE    = 2,
    TRAINER_TOGGLE_INF_SPRINT  = 3,
    TRAINER_TOGGLE_NEVER_WANTED = 4,
    TRAINER_CLEAR_WANTED       = 5,
    TRAINER_WEAPONS_SET_1      = 6,
    TRAINER_WEAPONS_SET_2      = 7,
    TRAINER_WEAPONS_SET_3      = 8,
    TRAINER_TOGGLE_INF_AMMO    = 9,
    TRAINER_REPAIR_FLIP_CAR    = 10,
    TRAINER_TOGGLE_CAR_GOD     = 11,
    TRAINER_MAX_STATS          = 12,
    TRAINER_GIVE_JETPACK       = 13,
    TRAINER_GIVE_PARACHUTE     = 14,
    TRAINER_TIME_MORNING       = 15,
    TRAINER_TIME_NOON          = 16,
    TRAINER_TIME_DUSK          = 17,
    TRAINER_TIME_MIDNIGHT      = 18,
    TRAINER_TOGGLE_LOCK_TIME   = 19,
    TRAINER_WEATHER_SUNNY      = 20,
    TRAINER_WEATHER_STORM      = 21,
    TRAINER_SPAWN_VEHICLE      = 22  /* arg = vehicle model ID */
} CleoTrainerAction;

void PortCleoTrainerEnqueue(int action, int arg);
int PortCleoTrainerGetToggleState(int toggleId);

/* Internal helpers shared across cleo_*.cpp */
void PortCleoTrainerTick(void);
void PortCleoOpcodesInit(void);
void PortCleoOpcodesResetForScript(CRunningScript *script);
int8_t PortCleoDispatchOpcode(CRunningScript *script, uint16_t opcode, uint8_t notFlag);
int PortCleoIsActiveScript(const CRunningScript *script);
void PortCleoMarkScriptError(CRunningScript *script, uint16_t opcode);
const char *PortCleoGetBaseDir(void);
const char *PortCleoGetCleoDir(void);

#ifdef __cplusplus
}
#endif
