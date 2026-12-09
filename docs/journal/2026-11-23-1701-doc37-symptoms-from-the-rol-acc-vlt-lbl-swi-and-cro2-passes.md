# 2026-11-23: symptoms from the rol, acc, vlt, lbl, swi and cro2 passes (doc37)

**Done:** I wrote up the rules from rol #3948, acc #3950, vlt #3951, lbl #3954, swi #3956 and cro2 #3957, the six passes
doc36 left. All six are merged. I re-read every libGTASA row I cite with `tools/lines.py --cols` in ../gtasa-android:

- TidyUpModelInfo2 2269/2272-2274, AddThisOne 3073/3074, FightStrike 1349/1351/1380-1382 and TestVerticalLineBox 2542
  (rol);
- weather 1603-1605, occlusion 68/93/821/822/837/838 and MenuSystem 675 (acc);
- UpdateVehicleEngineSound 3953/3955, SetupLighting 1028/1029, EnsureIplsAreInMemory 1026-1032 and
  _ColEntityCache_Update 775/779/792 (vlt);
- ProcessPlayerWeapon 895 (lbl);
- PreRender 415, SetDownTime 597/601, Dive 2653/2656, ScanForEventsNow 3711/3714, darkel 903, UpdateBoundingBoxCB
  1085/1089, InWater 6248/6250, ExtinguishFires 570 and Explode 1893 (swi).

I re-read every location list and DIE order with vlt's `vloc.py` and `llvm-dwarfdump`: TidyUpModelInfo2, the
escalator lengths, FightStrike, CBmx's frames, ProcessCommands300To399's headings, UpdateVehicleEngineSound,
ProcessReverseGear (abstract and concrete), GetObjectsInFrustum, _ColEntityCache_Update, ProcessCurrentString,
ProcessPlayerTrainBrakes, ProcessCommands1600To1699, ScanSectorList and PickNextNodeRandomly. I also checked these with
`llvm-dwarfdump`:

- the access levels acc relies on, and CPed's `m_eMoveState`;
- the library's `DW_TAG_label` and `DW_TAG_friend` counts (both 0) and its producers;
- the inlined `SetLodDistanceScale` records.

lbl's splice objects (`fm/lbl/cc/rows_*.txt`) give the line-0 and real-line store rows. PC's bytes at 4b3d00/4b3d0a and
5b8916/5b8a09 come from `llvm-objdump` on the compact exe.

New files:

- [11-23-1635, same-typed locals swapped by Android's drafting](../symptoms/2026-11-23-1635-same-typed-locals-androids-drafting-swapped-show-only-in-their-location-lists-so-vote-by-the-def-and-use-rows-lines-and-by-column-only-at-an-arithmetic-operator.md)
  (locals) covers rol's def/use method. It says to vote by line, and by column only at an arithmetic operator. It also
  covers settling `a = b` pairs by def rows, and notes that parameters can't swap.
- [11-23-1635, a reference accessor of a global object](../symptoms/2026-11-23-1635-a-reference-accessor-of-a-global-object-leaves-no-inlined-record-so-only-the-columns-shift-shows-it.md)
  (calls) covers acc's column arithmetic. It notes that Android's friend comments are wrong at those sites, and that
  RenderFogEffect's member read from folded 11-14-2039 was taken back.
- [11-23-1635, ranges, rows and DIE orders give a local's statement shape](../symptoms/2026-11-23-1635-libgtasas-ranges-rows-and-die-orders-give-a-locals-statement-shape-a-separate-assignment-the-order-first-set-a-copy-in-an-else-arm-or-an-if-not-a-ternary.md)
  (locals) holds vlt's four rules.
- [11-23-1635, clang 5 emits no label DIEs](../symptoms/2026-11-23-1635-clang-5-emits-no-label-dies-so-libgtasas-dwarf-cant-back-or-rule-out-a-goto-but-a-splice-tells-a-goto-from-a-duplicated-tail-by-its-line-0-row.md)
  (flow) is lbl's.
- [11-23-1635, a compare at the switch keyword's column](../symptoms/2026-11-23-1635-a-compare-at-the-switch-keywords-column-is-a-one-case-switch-when-the-operands-load-or-the-case-bodys-row-three-lines-down-confirms-it-a-braced-arms-closing-brace-puts-a-locals-select-there-too.md)
  (flow) holds swi's sweep and its rules: if-conversion, the body row, chance pairs, and switch to if.

Extended:

- 11-21-0401 (DW_AT_accessibility) got acc's rule that the access level picks the sites, not the spelling, because
  there are no friend records. It also got the `m_eMoveState` RV and aud35's evidence for the two PC-only sites.
- 11-23-1432 (constant initialisers) got cro2's classes and the 29 locals. It also got the two #3818 tags, the font
  RV, and more equal-point cases.
- 11-23-1015 and 11-20-1528 got a sentence pointing at the rol and swi files.

**Learned:** the DWARF can't speak to labels at all, so "backed" for a goto means Android's from-binary text or a
splice's line-0 row. A one-case switch adds `case k:` and `{`, so its first body row is 3 lines down, or 4 with a
braced case. That check works without the operand's load.

**Decided:**

- rol's rule gets its own file. It's a method with three conditions of its own, and 11-23-1015 is already long, so that
  file only links to it.
- acc's column rule gets its own file because it refines folded 11-14-2039, which can't be extended.
- vlt's four rules share one file because each is one function's evidence for one statement shape.
- I took in aud35's #3963 audit, which merged while I worked. It tagged occlusion.cpp's GetViewMatrix body (#3962) and
  backed both PC-only accessor sites. aud35's other confirmations needed no change.

**Next:** for the next docs pass, rol2 #3961 (the leads settled by def rows, and rolchk's D-register halves fix), shp
#3960, tal #3964 (duplicated against shared tails by line-0 rows, which lbl's file touches) and swi2 #3965 (round 2 of
switch against if, which extends swi's file). Also aud34 #3959 and aud35 #3963.
