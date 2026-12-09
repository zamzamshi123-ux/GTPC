# 2026-11-16: PedGroup.cpp's pad goes, replaced by declarations Android's text and the DWARF have (pad1)

**Done.** PedGroup.cpp's tagged pad of 15 `struct PedGroupPadN;` declarations (FAKEMATCH #2719) is gone, and with it the
tag. What takes its place, all ahead of TaskBasic.h:691 in PedGroup.cpp's unit:
- population.h: `FindCollisionZoneForCoors(CVector *, Int32 *, eLevelName *)`, `IsPointInSafeZone(CVector *)` and
  `FindClosestZoneForCoors(CVector *, Int32 *, eLevelName, eLevelName)`, after `MoveCarsAndPedsOutOfAbandonedZones` as
  libGTASA's DWARF has them (population.h:122-124, unnamed parameters) and Android's population.h:150-152. libGTASA defines
  none of the three, so they are declarations the original's header carried. +4, +2, +5.
- EventTypes.h: `CEventTypes();` and `~CEventTypes();` ahead of `eEventType`, user-declared at EventTypes.h:8-9 in the
  DWARF of PedGroup.cpp's own compile unit (the enum is at line 11), and in Android's EventTypes.h. +4.

That's +15, the pad's count, so `CTaskComplexSequence`'s constructor stays at 42823 (7 mod 64), the number it had with
the pad.

**How they were found.** The PedGroup CU's `decl_file` list (llvm-dwarfdump of CU 0x00d46b0d) against our include tree,
then every DWARF function or enumerator name our headers ahead of TaskBasic.h lack (asm16's missing.py, with its
destructor check fixed). The headers only PedGroup.cpp reads ahead of the constructor (fxSystem.h, formation.h,
taskallocator.h, pedplacement.h, AEFireAudioEntity.h) already have every DWARF declaration, so the count had to come
from shared headers. Costs measured with il-dump (constructor number, one item at a time):

| item | PedGroup | also moves |
|---|---|---|
| population.h's three zone declarations | +11 | Init_overlay, carctrl, train |
| EventTypes.h's constructor and destructor | +4 | EventHandler, Init_overlay, carctrl, train |
| TaskTypes.h's CTaskTypes / CTaskCategories constructor and destructor | +4 each | Camera too |
| Events.h's whole eEventPriorityList (70 more enumerators; PC's 53, 61, 63, 70, 71, 75 agree) | +70 | EventHandler, Init_overlay, carctrl, train |
| VisibilityPlugins.h's three unnamed-parameter declarations | +6 | Init_overlay, carctrl |
| Radar.h's GetBlipDifferenceToPlayer | +2 | Init_overlay |
| `#include "../Core/ModelIndices.h"` where Android's PedGroup.cpp has it | +169 | none |

Only population.h's three with EventTypes.h's two come to 15 as whole groups; the enum (70) needs 9 more, which only
an odd subset gives. The rest stay spare for the next PedGroup-visible change.

**Windows** (`/FI` sweeps, shifts -24..+24, mod 64). "Main" for PedGroup and carctrl was swept on eaf53a449; for the
other three it's #2767's map, as none of their sources or headers has changed since 4279470aa:

| function | shift here | main | after |
|---|---|---|---|
| PedGroup 5f8180 | 0 | 0 only | 0 only |
| EventHandler 4c2610 | +4 | -32..-13, -3..+31 | -24..-17, -7..+24 |
| train 6f8170 | +15 | -32..-3, -1..+31 | -24..-18, -16..+24 |
| Init_overlay 5bd830 | +15 | -32..-23, -21, -7..+31 | -22..+24 |
| carctrl 430050 | +15 | -24..-14, -10..+4, +9..+24 | -24..-18, -14..+24 |

carctrl's map isn't main's moved by 15, so not every symbol 430050 follows sits after the two headers (not looked into
further); its room upward goes from +4 to +24 or more. Camera.cpp, Stats.cpp, shopping.cpp and ControllerConfig.cpp read neither
header, so their windows are unchanged.

**Next.** eEventPriorityList (+70 in five units), the VisibilityPlugins.h and Radar.h dead declarations and
ModelIndices.h are measured above; a set of them summing to 0 mod 64 for PedGroup can land later without a pad.
