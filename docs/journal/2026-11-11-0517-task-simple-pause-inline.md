# 2026-11-11: CTaskSimplePause's virtuals inline

**Done:** `CTaskSimplePause`'s `Clone`, `GetTaskType`, `MakeAbortable`, `ProcessPed` and destructor (48e780 to 48e8a0,
filed under Events.cpp, #36) match from TaskCar.cpp, which already emitted its `??_G`, with the virtuals written inline
in TaskBasic.h as Android has them. They were declared out of line, so no compiled file emitted them.

**Learned:** the header change flips two pads that don't depend on CTaskSimplePause at all: PedGroup.cpp's
`CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTask` (5f8180, #1602, 9 bytes from 5f8467) and EventHandler.cpp's
`CEventHandler::ComputePotentialPedCollideResponse` (4c2610, #1157, 4 bytes from 4c27d4). The second one came back on
its own when TaskCar.h's drive mission tasks became inline as well (#1612), so it may not need re-tuning once both land.
The functions were accepted against a matching build made before the header change, as `try-func.py` refuses to accept
against one that doesn't match.

**Next:** the pads are the maintainer's to re-tune.
