# 2026-11-09: Game/Core/Physical.cpp copies other files emit (#6)

**Done:** 2 functions of #6 are inline copies that other compiled files already emit, and each matches its file's own
copy byte for byte, so they're recorded there with no new source: `CPhysical::GetMoveSpeed` (404460, from IplStore.cpp)
and `CPhysical::GetTurnSpeed` (470030, from script8.cpp).

**Learned:** their labels (`CPhysical__GetMoveSpeed`) aren't read by `c++filt`, which is why earlier scans missed them
(docs/symptoms, `labels-c-plus-plus-filt-cant-read`, in #1326).

**Left:** the rest of #6, as before.
