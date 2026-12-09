# 2026-11-15: GenerateOneRandomCar's declarations without a pad (fix2544)

**Done:** #2544's three declarations (cheat.h's MADDRIVERS_CHEAT, gamelogic.h's gbLARiots_NoPoliceCars,
VehicleModelInfo.h's IncreaseNumTimesUsed, all where Android has them) moved Camera.cpp by +4 (gamelogic.h +1,
VehicleModelInfo.h +3) and Init_overlay.cpp by +2 (cheat.h +1, gamelogic.h +1), flipping 518500, 51a740 and 5bd830.
Android's carctrl.cpp declares none of them locally, so they stay in the headers. Sweeps with N declarations at each
unit's top gave the windows: Camera.cpp matches at main 0, +2, -1..-10 and -15..-17; Init_overlay.cpp at main 0 and
-2..-48. The invented reserve getters (IsMovement and the rest) are in AnimBlendAssociation.h and WeaponInfo.h, which
PedGroup.cpp reads before TaskBasic.h:691, so dropping them would move 5f8180 off its one count. What paid instead:
- VehicleModelInfo.h's own GetClump went (Android and the DWARF have it in CClumpModelInfo only): -4 where called. Its
  copy at 4c73a0 now has CClumpModelInfo::GetClump's name in its row and still matches.
- Android's SetFlag/ClearFlag declarations (VehicleModelInfo.h:298) went in: +4. Without them, VehicleModelInfo.h is at
  -1 and CShopping::LoadStats (49b6a0) fails (it fails only at main -1 and -2).
- CMenuManager's nine alignment-only `_pad` members went: -9 in every unit that reads Frontend.h (Camera.cpp and
  Init_overlay.cpp, not PedGroup.cpp's critical range nor shopping.cpp).

Camera.cpp ends at main -5 (gHCM 12 in its 7-19), Init_overlay.cpp at -7, PedGroup.cpp unchanged. The full build
matches, try-func --all 0 failed, the nonmatching build builds and check-relocation shows only Radar's 9 known bytes.

**Learned:** symptom 2026-11-15-0134 (what each kind of header symbol costs, and how to find a unit's window).

**Next:** nothing for these three functions; the windows above say how much room Camera.cpp and Init_overlay.cpp have
for the next header change.
