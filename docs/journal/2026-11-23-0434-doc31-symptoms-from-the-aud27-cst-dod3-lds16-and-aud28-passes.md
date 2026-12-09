# 2026-11-23: symptoms from the aud27, cst, dod3, lds16 and aud28 passes (doc31)

**Done:** wrote up the rules from aud27 #3872, cst #3879, dod3 #3883, lds16 #3885 and aud28 #3888 that no symptoms
file had yet. I checked them against main (17790ff6f, then with origin/main merged), against libGTASA
(`tools/lines.py --cols` in ../gtasa-android, and unr's `llvm-dwarfdump` text in `~/.cache/gtasa-pc/fm/unr/dwinfo.txt`),
and against the passes' own logs.

New file:

- tools: [cite libGTASA's rows by their absolute line, and a DWARF local by the function that holds it](../symptoms/2026-11-23-0422-cite-libgtasas-rows-by-their-absolute-line-and-a-dwarf-local-by-the-function-that-holds-it.md),
  aud28's relative-row rule and aud27's overload rule (RealTimeShadow's two `bgColor`s).

Extended rather than duplicated:

- 11-23-0230 (cast type DIEs): cst's rules. A reference cast leaves no DIE. No `T *` in a unit means no pointer cast
  to T. A const cast and a non-const one leave different types, but a const cast to a local's type leaves nothing new,
  so its evidence is that the non-const type is missing (aud28). RW types aren't evidence. Spelling costs no symbol and
  no byte. I added cst2 (#3890)'s landings to the leads.
- 11-23-0047 (cl 13 folds `x * PI / 180.0f`): lds16's #3818 tags for Process_AimWeapon and Bike.cpp's two sites, and
  the rule that a one-column DEGTORAD that changes the bytes is a tag, not RV, when the file's other sites fold.
- 11-16-0431 (one-column lerps are macros): lds16's UNK_MACRO_51B850/51A740 landings in matching code, and
  ProcessFOVZoom's line-0 tail, whose 0:18 is the column of the row before it.
- 11-20-1049 (assignment inside a condition): SpecialEntityCalcCollisionSteps' code-less declaration line 1118.
- 11-19-2311 (count payments): dod3's round trip (PedGroup +62, Camera +64, without the PCH), CTask's enum, what is
  still blocked, the rooms after #3883, and CLoadingScreen::Pump dropped by aud27's inline rule. That file's note on the
  rule, "nothing points back has to include inline definitions", already agreed with aud27.
- 11-21-0444 (cwpredict): dod3's cost-0 `#if` hooks (`meas.py`) and the splits it measured.

**Learned:** three numbers in the passes' files were wrong or relative.

- dod3's "the literal-only map is the uniform map except at 22..28" leaves out 29 and 33. meas.json against
  `probe-full-base.txt` differs at 22-24, 26-29 and 33.
- 11-23-0047 had Bike.cpp's byte counts the wrong way round. The old comment's "(6 bytes, 14 with one)" meant 14 with
  either site and 6 with both, which lds16's logs show.
- cst's Bike row "43:39" is relative too. It's 5628:39, counted from the function's first row (5585), the same kind of
  slip as fin2's 358 that aud28 found.

**Decided:** I didn't write up lds16's TakePhotograph `int32 i = pool.GetSize();` (11-20-0710 has that rule) or its
roadblocks one-line `if` (11-23-0047's one-line-if file has it). dod3's carctrl and Camera split points are measured
facts for one tree, so they went in as examples, not as rules.

**Next:** write up cst2 (#3890)'s rules: a const local initialised from a non-const cast, `(CHeli*)` without a space
pinned by a column, and the typedef-pointer DIE for `TTaskComplexSeekEntityFixedPos`. The PCH-header leads need room in
both Camera and PedGroup together.
