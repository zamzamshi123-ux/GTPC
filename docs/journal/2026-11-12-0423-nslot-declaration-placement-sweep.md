# 2026-11-12: declaration-placement sweep over slot and frame drafts (nslot)

**Done:** a scripted sweep over the game drafts whose comments blame stack slots, slot colouring or the frame (27 of the
31 listed, plus 24 whose comments name a frame size). For each draft: every block-scope local declared at the function's
top (all at once, then one at a time), each function-scope local moved into the innermost block that holds its uses, a
local's uses wrapped in a block of their own, swaps of initialised declarations, `T x = e;` split into `T x; x = e;` for
class-type locals, `for (int i ...)` counters declared at the top, and chained assignments split. About 1500 variants,
scored by try-func's listing with stack offsets kept. No draft matched. Three came closer, each by declaring a vector
and then assigning it: `CWeaponEffects::Render` (0xf16 to 0xf24 bytes of 0xf30, 144 to 89 differing instructions),
`CCollision::ProcessSphereTriangle` (247 to 211 differing instructions, stack offsets aside) and `CBike::ProcessControl`
(40 to 31). The other drafts' comments now say what was tried.

**Learned:** under cl 13 the placement and order of scalar declarations changes nothing at all, unlike VC6 (#1909): see
docs/symptoms/2026-11-12-0406-*. What moves the frame is the form of class-type locals (a temporary or not) and, a
little, where they're declared. Two drafts' frames are explained but not fixed: `ProcessCommands100To199`'s extra 12
bytes are IS_POINT_ON_SCREEN's CVector temporary (TempCoors in its place gives the 0x38 frame but moves other slots),
and `KillPedWithCar`'s extra slot goes when fAnimPlaySpeed moves into the AffectsPed block, which drops a store the
original makes. `GetNearestCarPassengerDoor`'s slots match on today's main; only a seat test differs.

**Next:** the `T x; x = e;` form for vectors is cheap to try on every draft (`slots.py ... isplit`), not just slot ones.
Helpers: `/home/owner/.cache/gtasa-pc/helpers/nslot/` (slots.py sweep, vtry.py variant runner).
