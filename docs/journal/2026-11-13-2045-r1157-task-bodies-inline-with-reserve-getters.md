# 2026-11-13: the rest of #1157's task bodies inline, paid for with five reserve getters (r1157)

**Done.** `CTaskComplexStealCar::Clone` / `GetTaskType` (TaskCar.h) and the `GetTaskType` of `CTaskSimpleGunControl`,
`CTaskSimpleFightingControl`, `CTaskComplexKillPedOnFootArmed` and `CTaskSimpleGangDriveBy` (TaskAttack.h) are inline
again, as Android has them. With #2311's BeInGroup pair, all of #1157's out-of-line task bodies are back in their
headers. Everything still matches (full build, `try-func --all` 0 failed, `--nonmatching` builds).

**Room bought with the reserve (#2109).** The six bodies put Camera.cpp's three count-fragile functions together only at
N = 54-55 (9-10 symbols fewer). A test of every split of 0-12 dropped getters over WeaponInfo.h (4),
CAnimBlendStaticAssociation (3) and CAnimBlendAssociation (5) showed that Camera.cpp depends only on how many are
dropped, not on which: 0-2 fail, 3-7 all match (76 of 76 splits), 8-12 all fail. So every critical symbol of 518500,
51b120 and 51a740 sits after both headers. Five getters (15 symbols) is the middle of the window: the three static
`IsMovement` / `IsPartial` / `IsFacial` (only `CAnimManager::BlendAnimation` used them,
now `IsFlagSet(ABA_FLAG_ISSYNCRONISED / ISPARTIAL / FACIAL)` as Android writes) and CAnimBlendAssociation's
`IsRunning` / `IsRepeating` (AnimBlendNode.cpp, AnimBlendUpdate.cpp: `IsFlagSet(ASSOC_RUNNING / ASSOC_REPEAT)` as
Android). Four getters would leave 51a740 3 up and shopping 0 up; six would leave train 0 up.

Pads re-tuned by sweeping: PedGroup.cpp 37 -> 44 (still one bucket), Stats.cpp D0-D7 -> D0-D21 (the run is 21-24).
train.cpp's and EventHandler.cpp's comments now give their new counts; neither needed a pad.

Headroom, `nsweep.py --others` at line 1 of each unit (up / down), main a3f2f662f vs this branch:

| function | main | this branch |
|---|---|---|
| 518500 CCam::ProcessArrestCamOne | 32 / 10 | 36 / 10 |
| 51b120 CCam::Process_DW_CamManCam | 17 / 25 | 16 / 26 |
| 51a740 CCam::Process_DW_HeliChaseCam | 7 / 5 | 6 / 6 |
| 5f8180 PedGroup AllocateDefaultTasks | one bucket (pad 37) | one bucket (pad 44) |
| 55a780 CStats::ConstructStatLine (scattered) | 1 / 2 | 2 / 1 |
| 5bd830 cHandlingDataMgr::LoadHandlingData | 8 / 47 | 15 / 40 |
| 49b6a0 CShopping::LoadStats | 52 / 9 | 3 / 58 |
| 4c2610 ComputePotentialPedCollideResponse | 27 / 27 | 26 / 28 |
| 6f8170 CTrain::AddNearbyPedAsRandomPassenger | 54 / 8 | 61 / 1 |

shopping's and train's small numbers are narrow pits (2 bad counts and 1 bad count in 64), so 6+ more symbols (shopping)
or 3 fewer (train, one getter) are fine again. Both move with WeaponInfo.h and AnimBlendAssociation.h alike, so no choice
of getters spares them.

**Left on #1157:** the CHandShaker class declared in Camera.cpp instead of Camera.h (agents can't edit Camera.cpp),
EventHandler.cpp's 34-declaration pad, and TaskCollisionResponse.cpp's two classes kept out of TaskAnims.h.

**Reserve now:** 7 getters, WeaponInfo.h's GetCanAim / GetOnlyFreeAim / GetFirstPerson / GetHeavy and
CAnimBlendAssociation's IsPartial / IsMovement / IsFacial. Camera.cpp can lose 2 more (6 symbols) before 51a740 breaks.
Scripts in this worktree's `build/r1157/`: `combo.py` (drops w/s/a getters and compiles the fragile units),
`quick.sh` (one compile per fragile unit), `sweepall.sh`.
