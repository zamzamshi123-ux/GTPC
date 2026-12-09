# 2026-11-20: dat7, Population.cpp's `.bss` (#2746)

**Done:** Population.cpp's `.bss`, c0e998-c0fd00 (0x1368 bytes), is the original's. That covers datall's
c0ec78-c0fcb2 lead, the car and ped groups. Until now the file defined none of its `.bss`, and its row held only
the header constants (c0fcc0).
- **The definitions are Android's,** in one block ahead of the `.data`:
  - The plain globals, defined last to first: `m_PedGroups`, `m_CarGroups`, `m_nNumPedsInGroup`,
    `m_nNumCarsInGroup`, the counts, `m_CountDownToPedsAtStart`, `m_bIsHospital`, the gang car group and the three
    loaded groups.
  - Then the seven with an initialiser of zero, in Android's order, from `m_bDontCreateRandomGangMembers` (c0fcb2) to
    `CurrentWorldZone` (c0fcbc). This follows [2026-11-20-1342](../symptoms/2026-11-20-1342-under-the-precompiled-header-zero-initialised-globals-follow-the-plain-ones-in-definition-order.md).
  - Then the three `Regeneration` CVectors. They're dynamically initialised, so they come after the header
    constants (c0fcd8-c0fcfc). Nothing on PC reads them.
- **c0ec20-c0ec21**, which the asm had as a label of its own, is the end of `m_LoadedGangCars`: eleven
  46-byte groups run to c0ec22, where `m_bIsHospital` is. UpdatePedCount's `ms_nNumGang[type - PEDTYPE_GANG1]` reads
  through c0ec20 too, as ms_nNumGang's base less 28. A first try took the two bytes for an unread word, and
  `try-func.py --all` caught it: the scripts' `ms_nTotalMissionPeds` went to the placeholder. Android's
  `bZoneChangeHasHappened` has no place here: the bytes left are alignment.
- **population.h:** `SetPedGroupPed` moves ahead of `GetCarGroupCar`. population.h isn't precompiled, so its inlines
  touch the group arrays before the definitions do. The first to read `m_PedGroups` has to come before the first to
  read `m_CarGroups`, or the two arrays come out swapped. The count of declarations doesn't change. The count-fragile
  units that read the header (carctrl.cpp, Init_overlay.cpp, PedGroup.cpp, train.cpp) still match.
- **The row:** `data-rows.py --grow` moved it to c0e998. The three CVectors after the header constants made the
  section longer at its end too, so the row's size was raised by hand to 0x1368, to c0fd00, where `aTempColPoints`
  starts. The 40 bytes of asm/bss/00c0fcd8.asm are gone with its link.txt entry. The new definitions renumber
  TestSafeForRealObject's guard from `$S13` to `$S19` in config/data and aliases.

**Gates:** see the pull request. data-coverage.py on da480966f before and after: `.bss` 0x10b00 bytes in 45 files to
0xf7b0 in 43.
