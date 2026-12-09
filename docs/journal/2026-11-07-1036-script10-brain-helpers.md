# 2026-11-07: script10.cpp's script-brain helpers

**Done:** #29, `Game/Control/script10.cpp`. 20 functions match: the suppressed-car-model and blocked-vehicle-model arrays
(8), and `CScriptsForBrains`'s constructor, `Init`, `SwitchAllObjectBrainsWithThisID`, `AddNewScriptBrain`,
`MarkAttractorScriptBrainWithThisNameAsNoLongerNeeded`, `StartNewStreamedScriptBrain`, `StartAttractorScriptBrainWithThisName`,
`IsObjectWithinBrainActivationRange`, `StartOrRequestNewStreamedScriptBrain` and its `WithThisName` form,
`CheckIfNewEntityNeedsScript`, with `CTheScripts::ProcessWaitingForScriptBrainArray`. Five are drafts that differ only
in bytes the copy protection rewrote: `AddNewStreamedScriptBrainForCodeUse` (swapped base and index),
`GetIndexOfScriptBrainWithThisName` and `HasAttractorScriptBrainWithThisNameLoaded` (other encodings of `cmp` and `or`),
`RequestAttractorScriptBrainWithThisName` (a 5-byte `push 10h`) and `AddToWaitingForScriptBrainArray` (a 2-byte loop pad).
`script.h` gained `script_brain_struct`'s members, the rest of `CScriptsForBrains`, `entity_waiting_for_script_brain`, two
`CRunningScript` members (0xc8, 0xc9) and the arrays, in the shape #931 has them. `CObject` gained its brain-status enum
(as #931 has it) and `CPed` its `StreamedScriptBrainToLoad` at 0x794.

**Learned:** PC's source differs from Android's in small ways the asm shows: `Init` clears `RandomPedData` field by field
rather than `memset`ting `ScriptName`, `default_object_activation_range` is a `const float` kept in `.rdata` and loaded
each time, `CheckIfNewEntityNeedsScript` sets `bFound` before its call, `AddToWaitingForScriptBrainArray` tests
`free_index >= 0`, and `ProcessWaitingForScriptBrainArray` switches on `ScriptBrainStatus`. Two compiler findings are in
`docs/symptoms/` (zero-inits after an early return, and which member a loop pointer lands on). The cracked exe that
`docs/decompiling.md` says to compare a suspected rewrite against isn't on this machine, so the drafts' rewrites are
judged from their form alone.

**Decided:** Left in asm: both `ProcessCommands` switches (0x1920 and 0x1f00 bytes, over 200 commands and dozens of
classes not declared yet). The `CTaskComplexSeekEntity<CEntitySeekPosCalculatorStandard>` virtuals (46ef50 to 46fee0) and
`CTaskSimpleCarDriveTimed`'s (46f570 to 46f690) are header inlines that script10.obj emits only because
`ProcessCommands1900To1999` constructs the seek task, so they can't be emitted until it is. `ScriptTaskPickUpObject` has
two 5-byte `push imm` (a draft at best) and needs `CTaskSimpleHoldEntity` and `CTaskSimpleAffectSecondaryBehaviour` from
#924's `TaskSecondary.h`. The two `CTaskComplex` inlines at 421190, the `CTaskSimpleCarDriveTimed` constructor at 5ff940,
`CEntityScanner`'s two at 5ff980 and the `pow` copies at 46fff0 to 470010 are other files' inline copies.

**Next:** draft `ScriptTaskPickUpObject` once #924's `TaskSecondary.h` is on `main`. `RemoveFromWaitingForScriptBrainArray`
(46abc0) is in Android's script10.cpp and in this file's address range, but filed under script5 (#58).
