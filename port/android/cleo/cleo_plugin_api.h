/*
 * Modular CLEO Plugin SDK for GTA SA Android PC Port (ARM64)
 *
 * Native ARM64 plugins (.so) loaded from <game_dir>/cleo/plugins/ or
 * <game_dir>/plugins/ can use this C ABI to register custom CLEO opcodes
 * and interact safely with running scripts without hardcoding x86 addresses.
 */
#pragma once

#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

#define CLEO_PLUGIN_API_VERSION 1

typedef struct CleoScriptHandle CleoScriptHandle;

typedef enum CleoOpcodeResult
{
    CLEO_OR_CONTINUE = 0,  /* continue executing next opcode in this frame */
    CLEO_OR_WAIT     = 1,  /* yield script until next frame (e.g. wait 0) */
    CLEO_OR_HALT     = 2   /* terminate this script cleanly */
} CleoOpcodeResult;

typedef CleoOpcodeResult (*CleoOpcodeHandler)(CleoScriptHandle *script, uint16_t opcode);

/* Register a custom opcode handler (0x0A8C..0x7FFF). Returns 1 on success. */
int CleoRegisterOpcode(uint16_t opcode, CleoOpcodeHandler handler);

/* Read/write script parameters using the engine's ScriptParams & CRunningScript. */
void CleoCollectParams(CleoScriptHandle *script, int count);
void CleoStoreParams(CleoScriptHandle *script, int count);
int32_t CleoGetIntParam(int index);
void CleoSetIntParam(int index, int32_t value);
float CleoGetFloatParam(int index);
void CleoSetFloatParam(int index, float value);
void CleoReadStringParam(CleoScriptHandle *script, char *out, int maxLen);
void CleoUpdateCompareFlag(CleoScriptHandle *script, int flag);

/* Access local variables (0..41) safely. */
int32_t *CleoGetLocalVarPtr(CleoScriptHandle *script, uint32_t index);

/* Shared CLEO global variables (0..1023) across scripts. */
void CleoSetSharedVar(int index, int32_t value);
int32_t CleoGetSharedVar(int index);

/* Safe logging to port.log and logcat. */
void CleoLog(const char *fmt, ...);

#ifdef __cplusplus
}
#endif
