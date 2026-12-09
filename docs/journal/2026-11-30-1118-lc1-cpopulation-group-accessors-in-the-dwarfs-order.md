# 2026-11-30: CPopulation's group accessors in the DWARF's declaration order (#4475)

**Done:** two of streaming.obj's copies out of order, CPopulation::GetPedGroupPedIsEmpty (406eb0) and
GetCarGroupCarIsEmpty (406f00), are in place. population.h's in-class accessors (the eleven of GetPedGroupPedIsEmpty
to IsCarInCarGroup) now come in libGTASA's DWARF's declaration order (population.h:145-156). Measured on main
a488f03a8:

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too) |
| copies out of order (seq2 on the LINK 7 maps) | 89 in 25 objects | **87** in 25 (2 fixed, 0 new) |
| own functions out of place | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 6,164 bytes differ | **6,077** |
| `.bss` (bssdump) | | 0 of 473 objects differ |

`count-windows.py --shifts -2:2 --check config/count-windows.csv` passes: no window narrows.

**Learned:**
- The DWARF's declaration order of the thirteen group accessors (GetPedGroupPed :144 to IsCarInCarGroup :156) is the
  original's copy order in streaming.cpp's run: GetPedGroupPed 406e80, GetPedGroupPedIsEmpty 406eb0, GetCarGroupCar
  406ee0, GetCarGroupCarIsEmpty 406f00, GetNumPedsInGroup 406f20, GetNumCarsInGroup 406f40, IsCarInCarGroup 406f50.
- Ours had GetPedGroupPed and GetNumPedsInGroup out of the class (Android has all thirteen out of it) and the rest in
  another order. With all thirteen in the class in the DWARF's order, all four of streaming's population rows are in
  place, but that's 4 symbols fewer for every reader (2 per body taken into the class): carctrl's 430050 differs
  (2,396 bytes), and its window becomes -0..+1. Paying them back with two Set bodies out of the class, as Android has
  them, leaves 430050 failing (the in-class order changes the window's shape, not only its offset). population.h has no
  DWARF declaration ours lacks (GetDriverViewMult is mobile-only), so there's no backed payment.
- Keeping the two out of the class and reordering only the in-class bodies costs no symbol and places two of the four.
  The first body reading m_PedGroups is still ahead of the first reading m_CarGroups, so Population.cpp's `.bss` holds.

**Decided:** the 0-symbol form. The order is the DWARF's, said in the header's comment. Untagged.

**Next:** GetPedGroupPed (406e80) and GetNumPedsInGroup (406f20) want their bodies in the class: a 4-symbol payment
for population.h's readers with carctrl 430050 matching, which nothing backed gives.
