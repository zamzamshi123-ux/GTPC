# 2026-11-20: fmrest, FAKEMATCH classes L, I, V, W, H and D under the accepted classes

**Done:** sixteen tags in fmb's last six classes (#3296) become plain notes under classes the maintainer has already
accepted, or under one of the maintainer's case rulings. #1689, #1803, #2194, #2316, #2610 and #3017 have no tags left
and close.

- **U (three sites).**
  - #1689, VehicleDamage's constant-first rand test: the compare has no column of its own (fm-batch1), and Android's
    order is 1570 bytes off.
  - #2316, MatFXMaterialStreamRead's `!= NULL` tests: the rows can't tell `if (texture)` from `!= NULL` (rwnull), and
    any 3 to 8 explicit comparisons fit VC6's window (T as well).
  - #2820, ProjectileInfo's `pProjInfo->RemoveFXSystem`: libGTASA works the address out again for either spelling
    (780:57 and 785:19). The initialisers and the `if (1)` stay tagged.
- **P1 (five sites).**
  - #1803, RecordThisFrame's size loops and diPadInit's loop: neither function is in Android's text or libGTASA's
    DWARF.
  - #2194, GetWeapon's if chain: libGTASA's GetWeapon is the touch revision, which takes bShoulderPossible as an
    argument.
  - #2726, D3D9RasterClearGeneric's late minDistance/index and raster re-read: every other form is off (rtg). The goto
    and the volatile stay tagged.
- **O (two sites).**
  - #2167, Open's `!= 0` in d3d9rendst.c (T as well). The inlined_7fcac0 helper stays tagged.
  - #3024, InstTangent's ta/tb/tc pointers. crH measured every other form off. The volatile cp.y stays tagged.
- **RW/T (one site).** #2864, PlaneSectorStreamRead's badVersion flag. Its tag named an equal plain spelling,
  `if ((... || ...) != FALSE)`, and that spelling matches with no flag (try-func on babinwor.c: 0 failed). libGTASA's
  RW is another build. The empty then-arm stays tagged.
- **RV (one site).** #2739's RoofCoors: PC's frame excludes Android's CarriedObjectCoors (frame-model.py's whatif). The
  probes stay tagged.
- **K (four sites).**
  - #2610, RenderPickUpText: the `volatile WeaponType` is replaced with #2631's late-folded reader, as the maintainer
    ruled (#3296, 2026-11-20). deadst's form gives the whole file 0 failed.
  - #3017, ColAccel's dead `new CColAccelItem[]`: since dat8's #3603 it puts no object in .bss, the condition fmd set.
  - #3382, ModelInfo.cpp's `ms_lastPositionSearched = 0`: this follows the zero-initialiser ruling.
  - #3382, World.cpp's FilledColPointIndex: it was defined ahead of `#include "World.h"`. It is now `= 0` at Android's
    place, after the CWorld statics, under the same ruling. bss-order.py puts it after ms_nCurrentScanCode, as the
    original has it (b7cd7c), and the whole build matches.

**Not tried:** GenericGameStorage.h's four bodies (#3382). Under the same ruling, putting them back in the header
would take nine invented zero initialisers (ms_ValidSaveName and ms_bLoading..ms_WorkBuffer). It also isn't clear
whether zero-initialised globals come out in definition order or in its reverse.

**Found:**
- None of the seven V issues reads memory another thread or a callback writes. Android declares `volatile` only for
  CLoadingScreen's flags, cdstream, FileLoader_overlay's `index` and RW's RwSplitBits, and none of them is at these
  sites.
- None of class I's invented helpers has a counterpart among libGTASA's 16,411 DWARF subprogram names.
- The grading of every open site is on #3296.

**Gates:** see the pull request.
