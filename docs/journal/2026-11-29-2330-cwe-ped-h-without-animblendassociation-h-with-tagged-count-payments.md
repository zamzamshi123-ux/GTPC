# 2026-11-29: #3751 (cwe) Ped.h without AnimBlendAssociation.h, with tagged count payments in ControllerConfig and Stats

**Asked (maintainer, after the user allowed tagged invented count payments):** land the EventHandler row that my first
pass (2026-11-29-2130-cwe) found backed and count-blocked: Ped.h without AnimBlendAssociation.h, with replay.cpp's own
include, paying ControllerConfig's 52fe10 with backed symbols first and tagged invented ones for the rest.

## Done

- **Ped.h:** `class CAnimBlendAssociation;` in place of `#include "../Animation/AnimBlendAssociation.h"`. Neither
  Android's Ped.h nor libGTASA's DWARF Ped.h includes it, and Ped.h only uses the class by pointer.
  EventHandler.cpp then reads the header where it includes it itself, after Events.h, so IsFlagSet and GetBlendDelta's
  copies (4b84e0, 4b84f0) come after Events.h's getters and ahead of TaskSimpleDuck's, as in the original.
- **replay.cpp:** it calls the class's members (SetCurrentTime, SetSpeed, SetBlendAmount...), and was the only unit that
  didn't compile. It includes the header itself just ahead of CivilianPed.h, where it used to reach it through
  CivilianPed.h's Ped.h, so its order is the same as before.
- **The cost:** every unit that reads Ped.h and never includes AnimBlendAssociation.h loses its 299 symbols ahead of
  its keys (+21 mod 64). Two count-fragile functions are out of their room that way:
  - ControllerConfig's 52fe10 (room -0..+2; ActionText 79910 → 79611);
  - after #4394, Stats' 55a780 (room -2..+0; TheText 29414 → 29115).

  Camera.cpp reads AnimBlendAssociation.h ahead of Ped.h, so its numbers stay exactly main's.
- **The payments, both invented:** no backed symbol fits. ControllerConfig's DWARF-only locals are mobile forms (the
  widget loop's `ndx`, OSKeyboardKey's `key`), and Stats has none. 19-21 fewer would fit 52fe10 too, but there's
  nothing to take out, so each unit gets an enum that nothing reads, tagged `// FAKEMATCH (#N): count payment`:
  - ControllerConfig.cpp: `eControllerConfigCountPayment` after the includes, its tag and 43 enumerators, 44 symbols:
    -255, +1 mod 64 (#4405);
  - Stats.cpp: `eStatsCountPayment` right after PlayerPed.h's include, ahead of text.h, so TheText moves with the
    literals (after the includes it left TheText behind and 5 functions differed). Its tag and 41 enumerators are 42
    symbols: -257, -1 mod 64 (#4407).

| | copies out of order (seq2) | LINK 7 image, bytes differ: compact / patched | `.text` in place |
|-|-|-|-|
| main 3a84264a8 → this change | 169 → **167** (EventHandler.obj 3 → 1) | 22,873 / 21,450 → **22,357 / 20,934** | 0x426bbd → 0x426de0 |
| main 4f1902a2c (#4403, #4404, #4406) → this branch | 142 → **140** | 14,667 / 13,236 → **14,151 / 12,720** | 0x428956 → 0x428b79 |

The bytes (build `matches`, relink `matches`), bssdump (identical), `.rdata` and `.data` stay the same, and own stays 0.

`count-windows.py --shifts -2:2` on every count-fragile function: all match at 0.
- ControllerConfig 52fe10 is -1..+2 and PedGroup 5f8180 -2..+1. Stats 55a780 was -2..+1 on 3a84264a8, and after the merge it's -2..+2.
- AEPoliceScanner 4e6f60 is -2..+0, as on main.
- The rest are -2..+2.

## Next

- #4405 and #4407: find what the original's ControllerConfig.cpp and Stats.cpp had that ours lacks (or had less of)
  ahead of the keys, and replace the enums.
- EventHandler's last row, CPedIntelligence::ClearTaskEventResponse (4b8610), is still without a lever (the first pass's
  entry).
