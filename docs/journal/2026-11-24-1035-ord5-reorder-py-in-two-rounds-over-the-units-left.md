# 2026-11-24: #3750 (ord5) reorder.py in two rounds over the units left

**Asked:** after #4075 (include order), any other allowed lever on the units still out of place: definition order
within the .cpp.

**Baseline:** 208c7f645 (#4075 and #4076 in), `matches`, `link7.py --compare` 416 of 11810 functions out of place in 121 objects.

## Notes as I go

- `reorder.py --rounds 2` (a second search, refitted on the first one's object) over every game unit out of place,
  except #4075's six files. The 2-9 units and the six largest (TaskAttack.cpp, Events.cpp, Matrix.cpp, Ped.cpp,
  Vehicle.cpp, PedIntelligence.cpp) ran with `--time 60` or 120, and the 1s with `--time 60`. Thirteen small ones also
  ran with `--hoist` as a dry run first.
- Two units come out better, and no other unit does: PedIK.cpp's PointGunAtPosition defined after RotateTorso (1 to
  0), and TaskPartner.cpp's CTaskComplexBeInCouple::GetPartnerSide moved (1 to 0). Each function moves with the
  comments above it, nothing else moves, and neither file has a function-static guard to rename.

## Done

| unit | main | now |
|-|-|-|
| PedIK.cpp | 1 | 0 |
| TaskPartner.cpp | 1 | 0 |

`link7.py --compare`: 414 of 11810 functions out of place in 119 objects, against 416 in 121 on 208c7f645.

## Learned

- After the earlier passes, a two-round search over the whole list still finds a few one-function moves. It costs about
  an hour of two lanes. That is cheap enough to run again after any change to the precompiled header or the include
  orders.

## Left

- What's left doesn't move with definition order or include order (#4075's journal). Its cause is the open question
  on #3750.
