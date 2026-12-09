# 2026-11-23: symptoms from the cov, unr, dod, aud26, icl2, rsw8, hin and cnm passes (doc29)

**Done:** wrote up the rules from cov #3847, unr #3848, dod #3850, aud26 #3851, icl2 #3852, rsw8 #3853, hin #3855 and
cnm #3858 that no symptoms file had yet. I worked on origin/main b60dff99c. hin's #3855 was still open, so it is cited
by number and not merged. I checked the claims against that tree and #3855's head, against libGTASA's rows
(`tools/lines.py --cols` in ../gtasa-android) and against build.py and dual.py. UseEntryExit's `vmul` (52610a) and `vdiv`
(526112) are both at 6789:28. ComputeClosestPeds' rows are 739 [4 13 52] and 761 [3 12 51], PlaceObject's 1135 [10 21
24] and CMessages::Display's 228 [3 41 78]. dual.py compiles VC10's side without the PCH, and garages.cpp and tag.cpp
have 10 and 2 dual functions.

New files:

- tools: [tyc's line-diff tables held no header inlines](../symptoms/2026-11-23-0047-tycs-line-diff-tables-held-no-header-inlines-and-an-inline-only-function-is-compared-by-the-column-shapes-of-each-inlined-instances-own-lines.md)
  covers cov's kit, the classes of missing functions, and how inline-only functions are compared by column shapes.
- loops: [a loop bound's column gives its length, not its name](../symptoms/2026-11-23-0047-a-loop-bounds-column-gives-its-length-not-its-name-so-pin-the-headers-spacing-from-the-less-than-row-first.md)
  has unr's `<`-row spacing rule and cnm's PI, NUM_BIG_MESSAGE_ROWS and its lead lists.
- tools: [try-func --all's VC10 side compiles without the PCH](../symptoms/2026-11-23-0047-try-func-alls-vc10-side-compiles-without-the-precompiled-header-so-a-header-must-declare-every-parameter-type-it-uses-itself.md)
  is dod's garages.h `CPtrList` case.
- floats: [cl 13 folds `x * PI / 180.0f`](../symptoms/2026-11-23-0047-cl-13-folds-x-times-pi-over-180-into-one-multiply-so-the-folded-spelling-is-never-pc-evidence-and-libgtasas-columns-decide.md)
  is rsw8's DEGTORAD, with the bracket and rounding caveats of 11-13-2310 and 11-21-0355.
- flow: [an inlined call on its if's row was a one-line if](../symptoms/2026-11-23-0047-an-inlined-call-whose-call-line-is-its-ifs-row-line-was-a-one-line-if.md)
  is icl2's anchor rule, with the 28 sites.
- order: [cl 13's same bytes for for/while heads and swapped setters](../symptoms/2026-11-23-0047-cl-13-gives-the-same-bytes-for-a-for-or-a-while-loop-head-and-for-swapped-independent-inline-setters-but-not-two-stores-to-one-object-or-swapped-and-operands.md)
  covers icl2's equivalences and its two exceptions (the RV notes).
- tools: [a pure definition move leaves line-diff unchanged](../symptoms/2026-11-23-0047-a-pure-definition-move-leaves-line-diffs-results-unchanged-so-check-a-move-by-its-line-multiset-and-blank-separated-chunks.md)
  is rsw8's check of #3840.

Extended rather than duplicated:

- 11-20-2154 (for-init block): unr's result that a fully unrolled loop keeps the block, which corrects the "nobody has
  spliced an unrolled loop" lead and leaves the constructor reason as the only one of dwl's three that holds. It also
  has the landed header inlines (unr, cov, hin), hin's non-zero initialiser, and aud26's correction of fin's Wanted
  column reason. fin's 29-character AllocateTasks bound is corrected to 36.
- 11-22-2018 (chain rows): aud26's lowest-address rule was already in it (#3851), and it agrees with aud26's result
  file. Only the UseEntryExit paragraph changed, as rsw8 landed DEGTORAD.
- 11-22-2235 (icl's kit): the anchor and loop-form leads now point to the files that landed them, and there is
  icl2's `icmp.py` note.
- 11-19-2311 (count payments): dod's sweep (251 missing, 99 landed, 49 excluded, 103 blocked) and the rule that a
  header the PCH or a 0..0 unit reads takes no declaration without a backed payment in the same stream, with cnm's
  enumerator as a second case. ObrsPrintfString is now spent.
- 11-20-0038 (parameter names): hin's 25 of 1,836, CVector's `this->x = x`, and GetLodPtrList's `int32`.

**Learned:** p3d (#3574, 11-20-1050) had already compared header inlines in its own DWARF sweeps, so cov's "never
covered" holds for tyc's line-diff tables, not for every sweep, and the new file says so. rsw8's libGTASA addresses for
UseEntryExit (0x52607a-0x526094) don't fall inside the function (5260cc), so the file cites the addresses that lines.py
gives.

**Decided:** cov's Python 3.14 fork-context note stays in its result file, as rsw7's did for doc28 (it is about a
kit). cnm's side findings (Transmission's `m_GearRatio[0]`, clouds' `190.0f`, the `1.0`/`1.0f` suffixes) and aud26's
autopilot.h two-declarators-a-line lead are single leads, not rules.

**Next:** the ~50 folded `(PI / 180.0f)` sites against libGTASA's columns; cnm's loop-bound lengths if a backed name
turns up; a backed -1 for ControllerConfig's stream (NUM_BIG_MESSAGE_ROWS); IsUserModel/IsUserType's block.
