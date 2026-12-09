# 2026-11-14: solo75, Android issues from #2478 on, and RpClumpClone and _rxChaseDependencies

**Done**
- Read the PRs merged from #2478 to #2500 against Android's main and libGTASA's DWARF and line table. Opened thirteen issues
  on Almamu/gtasa-android-matching, #2583 to #2592: _rwPalQuantMatchImage (#2484), CameraBuildPerspClipPlanes
  (#2488), CameraUpdateZShiftScale, bavector.cpp's VectorMult* (one issue for the four), RwMatrixRotateOneMinusCosineSine,
  _rpAtomicResyncInterpolatedSphere (all #2487), RwTextureCreate (#1893), RtSlerpGetMatrix (#1936),
  CVehicleModelInfo::PreprocessHierarchy (#2480) and ProcessCommands700To799's temp_float (#1273). From the later
  PRs, #2596 (CPlaceable::GetPosition's if/return after the class, #2495) #2597 (GenerateOneRandomCar's
  bracketed Dist product, #2499) and #2598 (CTaskComplexSequence's members after its methods, #2493).
- Skipped: CTaskSimpleUseGun::ProcessPed (Android already has the set-then-clear form, from #2436), CPed's
  `(fHitGround = Magnitude2D())` (#2163: Android's own note calls the columns unconfirmed, and 3905 has an 18-column
  offset of the same kind), CBoat::PreRender's loop (#877: clang unrolled it, and the PC tag is still open), and
  #2478, #2479, #2481, #2483, #2485, #2489 and #2490-#2500 but #2493/#2495/#2499 (no Android text against them, or a PC-only or cl-only form).
- 749f70 and 80f0d0 after zsrv's 12 hours: notes only, no change in code.

**Learned**
- libGTASA's p2dep.cpp columns that sit four deeper than their neighbours (530, and 541 by three) fit an aligned `=`
  (`cluster     = ...`, `cluster2    = ...`), with both `=` 13 columns in. So these are assignments of their own, not
  continuations. VC6 makes the same code either way.

**Next**
- 80f0d0: VC6's colour log gives an iospec range ebx and cluster edi, where the original keeps both in stack slots and
  node in ebx. Something that lowers their priorities without being a count is still to be found.
