# 2026-11-30: CPopulation's group accessors where libGTASA's DWARF declares them (#4475)

**Done:** streaming.obj's last two CPopulation copies out of order, GetPedGroupPed (406e80) and GetNumPedsInGroup
(406f20), are in place. The thirteen group accessors (GetPedGroupPed to IsCarInCarGroup) are now declared where
libGTASA's arm64 DWARF declares them: last in CPopulation, after PickRiotRoadBlockCar (population.h:247-259, after
:242-244), in its order. The first eleven bodies are in the class. The last two, SetNumCarsInGroup and IsCarInCarGroup,
are defined after it, so the count is main's (main had GetPedGroupPed and GetNumPedsInGroup after it). The DWARF defines
all thirteen after the class in the same order (:278-353), and that order is the original's copy order. Measured on
main 6b1abc297:

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too), twice |
| copies out of order (cen6 on the LINK 7 maps) | 48 in 18 objects | **46** in 18 (2 fixed, 0 new) |
| adjacent original pairs (pairreg) | | 2 fixed, 0 reversed |
| own functions out of place | 0 of 473 | 0 of 473 |
| LINK 7 image (`--link-only --link7`) | 4,277 bytes differ | 4,290 (see below) |
| strict | 19,952 exact, 0 SUSPECT | the same |
| `.bss` (bssdump) | | 0 of 1,036 objects differ |
| non-`.text` symbols (mapgrep) | 12,875 | 12,875, none moved |

`try-func --all`: 0 failed. `--nonmatching` builds. check-relocation and data-coverage are as main's. `count-windows.py
--shifts -2:2 --check config/count-windows.csv` passes. crX's cwprobe `--full`: all -9..+14 at shift 0, as main's. The
joint rooms are main's except carctrl (-4..+2 to -3..+32), Init_overlay (-31..+29 to -31..+30) and train (-31..+7 to
-31..+8). objcmp: the population.h readers' objects differ only in `$L`/`$T` label numbers. Their functions' bytes,
labels normalised, are the same.

The image count rises by 13 because streaming.obj's seven population copies now run at a uniform +0x10, the same
shift as their neighbours. Main had them scattered between -0x40 and +0xd0. The run's order is now the original's. The
+0x10 comes from the rows still out ahead of it (math.h's three and GetBoundRadius).

**Learned:**
- carctrl's GenerateOneRandomCar (430050), the count-fragile function that stopped #4553's all-in-class form, depends
  on where GetNumPedsInGroup is *declared* in the class, not on where its body is. Measured with scratch compiles of
  carctrl.cpp, comparing per-function bytes with main's object:
  - Main's form with only GetNumPedsInGroup's declaration moved into the accessor block (its body still after the
    class): 430050 differs.
  - The same with the declaration back after bZoneChangeHasHappened: 430050 is the same.
  - Every split of the 13 into in-class and out-of-class bodies, with the block where main had it (after
    ChooseCivilianOccupation): 430050 differs. With the block at the class's end, as the DWARF has it, it's the same,
    whether all 13 bodies are in the class, the last two are out, or all 13 are out.
- The DWARF's exact form, all 13 bodies after the class, also matches and places both copies. But its 22 extra
  symbols move Init_overlay's cwprobe room from -31..+29 to -4..+32 and train's from -31..+7 to -26..+32. The split
  here keeps main's count.
- The first body that reads m_PedGroups (GetPedGroupPed) still comes before the first that reads m_CarGroups, so
  Population.cpp's `.bss` holds.

**Decided:** the DWARF's declaration place and order, untagged. The in-class/out-of-class split is fitted to keep the
count, as the header's comment says.

**Next:** streaming's other ten rows wait on its precompiled header's content (lc3's search, #4475).
