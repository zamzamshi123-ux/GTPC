# 2026-11-09: Game/Core/Placeable.cpp copies other files emit (#16)

**Done:** 2 functions of #16 are inline copies that other compiled files already emit, and each matches its file's own
copy byte for byte, so they're recorded there with no new source: `CPlaceable::GetMatrix` (411990, from Collision.cpp)
and `CPlaceable::SetPosition(float, float, float)` (420b80, from CutsceneMgr_overlay.cpp).

**Learned:** their labels (`CPlaceable__GetMatrix`) aren't read by `c++filt`, which is why earlier scans missed them
(docs/symptoms, `labels-c-plus-plus-filt-cant-read`, in #1326). Of SetPosition's two overloads only the three-float
one compares clean at 420b80.

**Left:** the rest of #16, as before.
