# 2026-11-15: the count-blocked header items, landed as a balanced set (hdrcombo)

**Done.** Re-measured every count-fragile function's window on main ce17254ec (`/FI` sweep, shifts 0-63, every matched
function of the nine units), measured each blocked item's shift per unit with `il-dump.py`, and landed the set that
keeps every function in its window:

- Pad.h: Android's `CMousePointerStateHelper::SetUpAndDownInverted` body (Frontend.cpp's out-of-line definition goes;
  572da0 still matches).
- messages.h: CMessages's DWARF enum `MAX_NUM_BIG_MESSAGES = 4`, used for `BIGMessages`' second bound.
- Paid for with DWARF enums and declarations in headers only the roomy units read: menusystem.h's
  `FindCarColourFromGrid`/`IsCarColourInGrid` (Stats only), QuadTree.h's child enum (with `mp_Children[NUM_CHILDREN]`),
  darkel.h's `DARKSTAT_*` and conversations.h's `AWKWARDSAY_*` (Init_overlay; darkel.h also EventHandler).

**Windows on ce17254ec** (top of the unit, mod 64):

| function | matches at |
|---|---|
| Camera 518500 | -32..+6, +8..+21, +23, +31 |
| Camera 51a740 | -13..-11, -6..+6, +22..+29 |
| Camera 51b120 | -21..+21 |
| Stats 55a780 | -31, -29..-26, -23, -20..-19, -17..-15, -12..-7, -5..-4, -2, 0..+1, +4..+6, +8, +14..+15, +22..+25, +29..+31 |
| Init_overlay 5bd830 | -32..-2, 0, +16..+31 |
| ControllerConfig 52fe10 | -32..-25, -20..-19, -14..-12, -8..+10, odd +13..+25, +27..+31 |
| PedGroup 5f8180 | 0 only |
| shopping 49b6a0 | -32..-4, -1..+31 |
| EventHandler 4c2610 | -32..-25, -15..+31 |
| train 6f8170 | -32..-18, -16..+31 |
| carctrl 430050 (and 4341c0, 435830) | -32..-29, -25..+15, +18..+31 |

Init_overlay is wider than #2655 said: only -1 and +1..+15 fail.

**Shift of each item** (Camera, Stats, Init_overlay, ControllerConfig, PedGroup, shopping, EventHandler, train, carctrl):

| item | CAM | ST | INI | CC | PG | SH | EH | TR | CAR | landed |
|---|---|---|---|---|---|---|---|---|---|---|
| Pad.h SetUpAndDownInverted body | +2 | +2 | +2 | +2 | 0 | 0 | 0 | +2 | 0 | yes |
| messages.h MAX_NUM_BIG_MESSAGES | +2 | 0 | +2 | +2 | 0 | 0 | 0 | 0 | 0 | yes |
| menusystem.h two declarations | 0 | +6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | yes |
| QuadTree.h child enum | 0 | 0 | +6 | 0 | 0 | 0 | 0 | 0 | 0 | yes |
| darkel.h DARKSTAT_* | 0 | 0 | +6 | 0 | 0 | 0 | +6 | 0 | 0 | yes |
| conversations.h AWKWARDSAY_* | 0 | 0 | +4 | 0 | 0 | 0 | 0 | 0 | 0 | yes |
| conversations.h P2PSTATE_* | 0 | 0 | +5 | 0 | 0 | 0 | 0 | 0 | 0 | no (spare) |
| onsctime.h COUNTER_DISPLAY_* | 0 | 0 | +4 | 0 | 0 | 0 | 0 | 0 | 0 | no (spare) |
| roadblocks.h MAXNUM* enums | 0 | 0 | +4 | 0 | 0 | 0 | 0 | 0 | +4 | no (spare) |
| PedIntelligence.h IsPedStuckInAir/ClearPedStuckInAir bodies | +4 | 0 | +4 | 0 | +4 | 0 | +4 | +4 | +4 | no |
| PedIntelligence.h GetTaskSecondarySay body | +2 | 0 | +2 | 0 | +2 | 0 | -1 | +2 | +2 | no |
| Pool.h GetSlot after the class | +2 | +2 | +2 | 0 | +2 | +2 | +2 | +2 | +2 | no |
| Camera.h PED_MAX_ZOOM_IN/OUT | +4 | +4 | +4 | +4 | +4 | +4 | +4 | +4 | +4 | no |
| **landed set** | **+4** | **+8** | **+20** | **+4** | **0** | **0** | **+6** | **+2** | **0** | |

**Learned.**
- Pad.h and messages.h aren't in PedGroup.cpp's unit, so their items only need Init_overlay and Stats paid for, and
  both have headers of their own: Init_overlay reads about sixty headers no other tight unit reads (QuadTree.h,
  conversations.h, onsctime.h, setpieces.h, Interiors/...), and Stats reads menusystem.h and localisation.h alone. The
  DWARF has anonymous enums and declarations missing from several of them (an enumerator costs 1, a body-less static
  member declaration with two named parameters 3), so Init_overlay and Stats can be tuned with backed text.
- Everything PedGroup reads ahead of TaskBasic.h:691 has to net 0 mod 64, and there's no backed removal left there
  (CAnimBlendSequence::KeyFramesInBlock is ours, but its callers read the bitfield, and AnimBlendSequence.h says
  Android's IsFlagSet test doesn't give that code; not tried here). The PedGroup-visible backed additions that leave Camera, Stats and ControllerConfig alone are in Events.h
  (Android's whole eEventPriorityList, about 71 more enumerators than our partial one; small enums), population.h,
  PedGroup.h and TaskBasic.h, and none sums with the PedIntelligence.h/Pool.h items to 64. So those stay blocked.
- Camera.cpp's 509860, 509880/509890 (CPad::GetPedWalk, DisableControlsCamera/EnableControlsCamera) and 5098e0 aren't
  held by counts: only the CamControl draft uses them.

**Next.** A PedGroup set needs PedGroup-visible backed additions summing to 64 with Camera, Stats and ControllerConfig
paid for separately. The spare Init_overlay enums above (P2PSTATE_* +5, COUNTER_DISPLAY_* +4, roadblocks +4,
setpieces.h's SP_* and zones.h's POPRACE_* in the DWARF) are room for later Init_overlay items. Helpers:
helpers/hdrcombo/ (fisweep.py, summ.py, items.py, meas.sh, miss.py).
