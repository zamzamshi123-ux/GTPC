# 2026-11-08: TaskGoTo.cpp's door, entry-exit, slide and investigate tasks

**Done**: the fifth part of #52, on top of #978, #1001, #1017 and #1035. `CTaskComplexGotoDoorAndOpen`,
`CTaskComplexUseEntryExit`'s out-of-line members (nothing on PC constructs it, so it has no vtable), `CTaskSimpleSlideToCoord`,
`CTaskComplexInvestigateDisturbance` (`CTask_870010`), the `CTaskComplexSeekEntity<CEntitySeekPosCalculatorFixedPos>` instance it
creates (`CTask_87004C`, with script9.cpp's template definitions and Android's `ControlSubTask`),
`CTaskComplexFollowNodeRouteShooting`'s three functions, the route, seek-calculator and `CPedIntelligence` inline copies at the
head of the file, and `CEventInteriorUseInfo`'s copies, which are TaskInterior.cpp's: 63 functions match (55 in TaskGoTo.cpp, 8 in TaskInterior.cpp), with three drafts
(the door's `CreateFirstSubTask`, the seek instance's `CreateNextSubTask` and `ControlSubTask`).

**Learned**: PC's door task gives the player's controls back in its destructor, which Android's doesn't; the slide's
heading test needs the desired heading loaded first (FAKEMATCH #1053); a switch case whose body is the default's still leaves
a `sub` in the compare chain; the seek instance passes two 2.0f constants of its own where Android has literals; `5e7ec0`'s
label (`CPed__RemoveFromTurretMode`) is `CPed::DettachPedFromEntity`.

**Decided**: `CEventInteriorUseInfo`'s members are defined in TaskInterior.cpp, where their copies sit, rather than made
inline in Events.h; the seek instance's `ControlSubTask` stays compiled as a draft so that `ComputeSeekPos`'s copy exists;
TaskGoTo.h's `CTaskComplexInvestigateDisturbance` is #1015's text, and PedIntelligence.h's lines are #264's and #239's.
`674e90` stays in asm: a setter of a 4-byte member at 0x28 (`CTaskComplexFollowNodeRoute::SetStartNode` fits, but nothing here
emits it), and so do `667990`/`6679a0`, the copies `CTaskSimpleGoToPoint::ProcessPed` (`66d710`) uses.

**Next**: `66d710` needs #55's `CEventScanner` in `CPedIntelligence` and probably two label renames (`CSurfaceData__IsSprint`,
`CPlayerPed__GetMovingSpeed`, which sits where Android calls `ControlButtonSprint`); the drafts of the earlier parts are unchanged.
