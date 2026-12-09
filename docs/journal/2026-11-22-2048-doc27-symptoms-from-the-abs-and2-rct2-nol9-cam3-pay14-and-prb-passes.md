# 2026-11-22: symptoms from the abs, and2, rct2, nol9, cam3, pay14 and prb passes (doc27)

**Done:** wrote up the rules from abs #3827, and2 #3828, rct2 #3829, nol9 #3830, cam3 #3832, pay14 #3833 and prb (no
PR) that no symptoms file had yet, on origin/main 878f4f3b0, then merged 4f822bb64 (#3837-#3839). Added three rules
from aud25's #3837, which the coordinator asked for. Claims were checked against that tree (the tags, comments and data rows cited), the passes'
result files, the PR bodies (#3788's "LLVM artefacts" wording, #3835, #3837), and libGTASA's DWARF with
`llvm-dwarfdump --name`. That covered ClearPreviousBriefArray's flat `C` (643 under 641) and FindUpgradeCB's
location-less `upgrade` (7983) with `GetUpgradeId` inlined at call line 7983.

New file:

- order: [a merged chained store's row column sits on one member's `=`](../symptoms/2026-11-22-2018-a-merged-chained-stores-row-column-sits-on-one-members-equals-so-the-rows-tell-a-chain-from-one-store-a-line.md)
  covers rct2's JetPack and CHeli forms with aud25's FxSys caveat, and chn's #3835 sweep, which applied it. A
  correction line now sits in 11-20-1526's chained-assignment bullet, whose old reading was wrong.

Extended rather than duplicated:

- 11-20-2154 (for-init block): abs's ClearPreviousBriefArray splice, and why dwl's three "artefact" reasons don't hold.
  The unrolled case is still unmeasured. 11-22-1124 (constructor body block): a constructor's for-init counter is at
  depth 1 either way (CQuadTreeNode);
- 11-22-1124 (inline-only abstract trees): the inlined children's call lines place a split initialiser
  (ConstructPtrList);
- 11-20-1528 (`if (x) return a; else`): CameraToIgnoreThisObject, where the `else` costs 39 bytes, against erf's four
  free ones;
- 11-16-0051 (wrap rows): and2's wrapchk.py. 11-20-1531 (the `&&` split): and2's 11 splits, the relaxed region rule,
  the two checked joins, and `||` against else-if never landing. 11-16-2352 (statics renumber): one split moving a
  scope number by three;
- 11-20-0710 (call lines): a no-location local paired by its initialiser's call line. 11-22-1543 (named copies): nol9's
  adds, three tags (including the x87 register swap) and the LoadCollisionFile RV note. aud25's cite fixes went in
  there (Renderer.cpp:660, pathfind.cpp:2296), and so did CandidateLink's reason: a missing location doesn't mean
  never set;
- 11-21-1657 (constant initialisers): aud25's nNoOfCollisions, a leading 0 range on a used local;
- 11-20-1313 (Birdy key): cam3's WellBufferMe measurement, with the gHandShaker-before-static condition. 11-21-0720
  (Camera's own stream): the 11 repeated includes at 0, and pricing with `cwprobe --own` after a PCH change past
  vector.h;
- 11-19-2311 (count payments): removing unbacked declarations (cam3), and DWARF-only members against mobile's
  definitions (pay14). 11-19-1828 (headers that pay units apart): pay14's one-unit headers. 11-22-1800 (free-function
  forward declarations): #3824 closed by pay14;
- 11-20-0230 (numbering probes): prb's 17 tags under the PCH, own-stream and mid-stream classes.

**Learned:** cam3's redundant-include rule was already in 11-21-0720 (Boat.h's note), so it went in as a measurement
that confirms it. 11-16-2352's examples already showed jumps of two and three, but no sentence said so. rct2's chain
rule overturns lhd's reading in 11-20-1526. The JetPack evidence is weaker for the equal-length FxSys pair (aud25).
prb's "ten single-class" count is nine single-class functions plus ProcessLookAroundCam's two classes. The file
gives the split by function. I didn't touch 11-22-1800-pcs-bytes-rule, because #3837 rewords it (now merged). fin #3838 and icl #3839 landed while
this was written; 11-20-2154 and 11-20-0710 got one sentence each pointing at them.

**Decided:** only the chain rule got a new file. Every other rule refines a file that already exists, and a new file
would split its evidence. nol9's "match unit names on file paths" is a fix to its kit, so it stays in nol9's result.

**Next:** a docs pass for fin #3838 and icl #3839 (their leads: unrolled loops, header inlines' flat counters, the
loop-form `T p = list.GetHeadPtr();` sites), measuring one unrolled loop's flat counter, the
CCurrentVehicle::Display 255:22 column (aud25: a folded second `&&` operand?), cam3's spare handy.h removals for
Init_overlay, pay14's cranes.h/cargen.h spares, and chn's unswept chain lines (201, in functions tyc couldn't map).
