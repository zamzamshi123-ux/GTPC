# 2026-11-23: symptoms from the aud34, shp, rol2, aud35, tal, swi2 and cro3 passes (doc38)

**Done:** I wrote up the rules from aud34 #3959, shp #3960, rol2 #3961, aud35 #3963, tal #3964, swi2 #3965 and cro3
#3966, the seven passes doc37 left. All seven are merged. I re-read every libGTASA row I cite with `tools/lines.py
--cols` in ../gtasa-android:

- DoTailLightEffect 10806/10811 (aud34);
- CopyGeometry 1570/1571/1629/1630, endCache 158/159, BoneNode_c::Limit 308/309/340/341, GetWheelPosn 1569/1570,
  IsAtomicVisible 1527/1528, AddProjectile 307-309, PreprocessClothesDesc 490/491, and the three `AffectsPed` D+1 rows
  1340, 4295 and 4028 (shp);
- ProcessCommands300To399 1728/1751, ProcessCommands2000To2099 1065/1068/1079, ProcessCommands1400To1499 1403/1564/1566,
  ProcessCommands1500To1599 5323/5324/5486/5619 and LoadClothesFile 316/317/329 (rol2);
- occlusion 68/93/821/822/837/838 (aud35);
- StreamRequiredAnims 622-635, ReduceTree's line-0 tail, SwapTexturesRound's line-0 pair, ScanForBlockedNodes 3291/3296,
  ComputeDamageAnim 3119/3121 and CShadowCamera::Create 70/77 and its line-0 tail (tal);
- RemoveEntityInsteadOfProcessingIt 4810/4813, GetDiscInDrive 930/933/947, ClearSpaceForMissionEntity 6065/6071/6073,
  both StopCurrentSpeech (1614/1634, 3205/3209/3230/3237/3239/3240), GenerateOneRandomCar 1165/1168/1525/1528,
  Explode 1893/1899, PositionAttachedEntity 5810 and ComputeDamageAnim 3338/3420 (swi2).

I re-read every location list and DIE order with a batch form of vlt's `vloc.py`, which reads aud34's cached
`llvm-dwarfdump` of libGTASA once (`~/.cache/gtasa-pc/fm/doc38/kit/bvloc.py`, output `vloc-all.txt`). It also follows
an out-of-line inline copy's `DW_AT_abstract_origin` to its declaration, which vloc's lookup misses. The two Slerp
copies' `fAlpha` ranges came from there, and so did shp's, rol2's and cro3's DIEs, FreeUpParticle and
DoTailLightEffect. Android's Camera.h:932/935 and its `git log -L` were read for aud35's accessor rule. Every line of
ours is cited as it stands on main 33adbefa1, which is merged in, with the enclosing function checked. That merge moved
two cites (carctrl.cpp by -2, AEVehicleAudioEntity.cpp by +11), and both are re-pointed.

New files:

- [11-23-1817, a row on a local's DWARF line](../symptoms/2026-11-23-1817-a-row-on-a-locals-dwarf-line-with-its-value-set-there-is-an-initialiser-at-the-use-no-row-there-is-a-bare-declaration-and-the-columns-decide.md)
  (locals) holds shp's D/R reading, its four landing conditions, and its two limits: a copy initialiser emits no code,
  and R-D is necessary but not sufficient.
- [11-23-1817, a store or call on a libGTASA line-0 row](../symptoms/2026-11-23-1817-a-store-or-call-on-a-libgtasa-line-0-row-is-copies-merged-so-the-original-wrote-it-more-than-once-and-if-a-or-b-x-k-is-two-arms.md)
  (flow) holds tal's sweep, its `if (A || B) x = k;` split, and the rule to check lexical blocks before moving a
  declaration out of an arm.
- [11-23-1817, a file-local body for a header inline](../symptoms/2026-11-23-1817-a-file-local-body-for-a-header-inline-is-backed-only-while-that-file-is-its-only-user-so-a-second-user-tags-the-copies-and-keeps-the-reads.md)
  (calls) holds aud35's #3962 rule and the accessor rule for PC-only sites.

Extended:

- 11-23-1635 (same-typed locals) got rol2's rules: a float in `D<n>` is `s<2n>`, script switches reuse locals case by
  case, and in `X = f(...)` the call's column moves with X. It also got the six renames and the leads left.
- 11-23-1635 (switch keyword's column, which aud36's #3969 renamed while I worked) got swi2's leading-`||` rule, the
  six switches, the qualifier column, and R*'s case indentation. Its earlier reading of Explode as a two-case switch is
  marked wrong. aud36's darkel correction and my addition merged without conflict.
- 11-23-1432 (constant initialisers) got cro3's round: line-diff `--keep` shifts range starts, the word-for-word
  splice, and the seventeen locals.
- 11-19-2311 (the splice test) got aud34's exact-landed-text rule, with DoTailLightEffect's variants and
  FreeUpParticle.
- 11-23-0422 (citing) got aud34's rule for an inlined copy's locals, with the two Slerp copies.
- 11-21-0401 (accessibility) got the Camera.h lines for the IsSphereVisible inline, and a link to the new calls file.

**Learned:** three of the passes' claims needed rewording once checked against the DWARF and rows. rol2, and aud36 after
it, said `pToken4` has no range. But the fifth word's `str r0, [sp]` on 330:16 ends at +0x1c6, where `pToken4`'s first
entry starts. clang wrote that entry as `DW_OP_reg13 SP`, where `pToken3`'s `[sp, #0x8]` slot is `DW_OP_breg13 SP+8`, so
it looks like the `[sp]` slot, and the def row names `pToken4` directly. cro3 argued for moving `requiredGangs` above
the early return from "5648 < 5654". In libGTASA the early return's test is on 5643 (its `bxeq lr` on 5753:1),
`requiredGangs`' zero store is on 5648:8 after it, and 5654 is the first gang loop. The argument is unclear, so I left
it out. shp's `AffectsPed` columns :9/:117 hold only for the collision one, and the other two have :8/:114.

**Decided:**

- aud34's two rules went into the files they refine, the splice test and the citation rule, and not into a new file.
  Its DoTailLightEffect fix was already in 11-23-1015.
- shp gets its own file, because it's a tree-wide method with landing conditions of its own. vlt's file only covers
  the tagged sites.
- tal gets its own file and links lbl's, because lbl's is about labels.
- aud35's rule is about where an inline body may live, so it goes under calls, next to the inline-copy rows.

- tal's two leads (Create, ProcessNitro) landed in tal2 #3971 while I worked. The tal file says so in one sentence
  and leaves the details to the next pass. aud36's confirmation of shp's "no row on D" check went into the shp file.

**Next:** for the next docs pass, aud36 #3969 (darkel's braced if/else is already in the swi file, but not its other
confirmations), rol3 #3970 (the fixed checker run tree-wide, ImproveNearClip, and a new #3818 tag) and tal2 #3971
(Create's guard arms, ProcessNitro's arm copies, DrawControllerSetupScreen's store order). The leads stay in each
pass's result file: shp's 31 splits, swi2's EXECUTIVE/POORFAMILY switch, and cro3's 128 functions that don't compile in
Android's file.
