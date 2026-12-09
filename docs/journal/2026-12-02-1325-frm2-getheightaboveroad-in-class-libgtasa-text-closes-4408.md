# 2026-12-02: CVehicle::GetHeightAboveRoad back in the class, with libGTASA's text (closes #4408)

**Done:** FAKEMATCH #4408 goes. GetHeightAboveRoad's body is back in CVehicle's class (slot 53, Vehicle.h:565 in
libGTASA), written as libGTASA's line table spells it:
`return -1.0f * CModelInfo::GetColModel(m_nModelIndex).GetBoundBoxMin().z;`. Vehicle.obj's copy still comes at the end
of CVehicle's vtable group (6d63f0, after VehicleDamage and ahead of DeleteRwObject), with the same bytes everywhere.
ClutchDisengaged's declaration (DWARF Vehicle.h:579), which #4410 took out to pay for the out-of-class symbol, comes back.

**Evidence (libGTASA's line table, Android's `tools/lines.py --cols`):**
- armv7: Vehicle.h:565 column 84 is the `ldrsh` of the model index, column 116 the load of `.z`, column 45 the sign
  flip and `bx lr`. arm64: :565:58 is the `fneg`, :565:45 the `ret`, :565:116 the load.
- Written with one tab, `virtual float GetHeightAboveRoad() const { return -1.0f * CModelInfo::GetColModel(m_nModelIndex).GetBoundBoxMin().z; }`
  puts `return` at 45, the `*` at 58, `m_nModelIndex` at 84 and `z` at 116. All four fit. The model index is read
  directly (an accessor's load would be on its own header's row).
- The DWARF's only inline record in the body is CModelInfo::GetColModel(int) (ModelInfo.h:82), with GetModelInfo
  (:113) and CBaseModelInfo::GetColModel (BaseModelInfo.h:121) inside it. GetBoundBoxMin returns a member at offset 0,
  so it has no code and no record, the same as mm's GetHeapBlockFromMemPtr (#4781).
- PC's text went through `CModelInfo::GetModelInfo(GetModelIndex())->GetColModel()` instead. The bytes are the same.

**Why it places it (real cl 13 scratch compiles of Vehicle.cpp on its .pch):**
- CModelInfo::GetColModel(int) is an in-class body that inlines GetModelInfo, which ModelInfo.h defines after the
  class (libGTASA's ModelInfo.h:110 too), so it waits a pass: its copy is in Vehicle.obj's second pass.
- An in-class virtual that inlines a waiting body waits too, and a waiting member of a vtable group comes after the
  group's other members. With libGTASA's text, GetHeightAboveRoad comes after VehicleDamage: out 0, 424 of 424
  functions with the same bytes and relocations.
- With PC's old text in the class, nothing waits and it comes in definition order, after DoBurstAndSoftGroundRatios
  (out 1). That's why #4408 moved it after the class.

**Count:** the body back in the class is one symbol less than the out-of-class definition, and ClutchDisengaged's
declaration is one more. Readers of Vehicle.h keep their early keys; their later `$L`/`$T` numbers move up by one
(141 objects, debug and label numbers only; without ClutchDisengaged the early ones move down by one instead). Every
count window holds: cwprobe --full's joint rooms are exactly main's and `count-windows --check` passes.

**Measured** (main 1b54afb45, both runs in `.wt/frm2`):
- build.py `matches` 23343eaae1b8ec10 twice, and the normal exe matches.
- LINK 7: copies out of order 7 in 3 objects = main's; own 0; objects at the original's address 880/883 = main's;
  `.text` in place 0x42af41 = main's; pairreg fixed 0, regressed 0; newsyms: none new, lost or moved.
- The `--link-only --link7` image: 206 bytes differ, the same as main's. Strict: 20,215 exact, 0 SUSPECT.
- try-func --all: 0 failed. `--nonmatching` builds. check-relocation and data-coverage (0x0 of 0xc3) as main's.
- objcmp: 333 objects identical, 143 differ. With cl's `$L`/`$T` label numbers normalised (fncmp), every function
  of every object keeps its bytes and relocations; boat.obj and train.obj also write their unused COMDAT copies and
  constants in another order (LINK takes those from Vehicle.obj). Vehicle.obj keeps all 424 functions.
- `.bss`: 0 of 1,036 objects differ. cwprobe --full: joint rooms identical to main's. `count-windows --check` passes;
  config/count-windows.csv is unchanged.
