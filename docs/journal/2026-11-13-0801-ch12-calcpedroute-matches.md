# 2026-11-13: CPedPath::CalcPedRoute matches, from the inliner's weight formula (ch12)

**Done:** `CPedPath::CalcPedRoute` (453690, #25, 1856 bytes) matches. It was a draft 1833 bytes off because cl inlined
`PossiblyAddThisNode` at the eight sites where the original calls it. `sub_452F90` (a bare `ret` after pathfind.cpp's
last function) stays in asm: Android's empty `SwapEndianness(CPathNode *)` specialisation, defined at the top of
pathfind.cpp, comes out ahead of `CPathFind::Init`, not there, so nothing names it.

- **The inlining.** C2's code for `weighted` (107717f0-1077181c) is `(early * 1e8 / frequency + 2 * early) / 3`, the
  frequency being its estimate for the call's block. Scratch tests gave the estimate's rules: an `if` 0.7, a loop 4 to
  8, and, the one that matters here, everything after a `for` with an increment counted as inside it. With Android's
  three `for` loops ahead of the search every site sat on the floor (55 = 83 * 2/3). The sector and `aDistList` loops
  as `while` (FAKEMATCH #2181) and `!Done` in the inner loop's condition bring all eight to 74 or more, with
  `AdvanceCurrentScanCode` still inlined after the node loop's `for`: 519 bytes.
- **The layout.** `return false` as the last block: the walk back inside `if (Done)`, one `if (Done || CurrentDist ==
  414) break;` in the loop. The target node's stores through `aNodes[TargetX][TargetY]`, and `pCurrentNode =
  pStartNode` ahead of `*pNumNodesGiven = 0`: 2 bytes.
- **The last add.** `Start.z + Target.z` against the original's Target first: the z members are numbered late as only
  the inline operators reach them. A direct mention of `StartCoors.z` fixes it; it's a dead store to Android's unused
  `NodeCoors` (FAKEMATCH #2182).

**Learned:** the three docs/symptoms/2026-11-13-0801-* files: the weight formula and the frequency table, late-numbered
members, and the failing return laid out last.

**Decided:** tag the `while` loops and the dead store, as neither reads better than Android's; leave the `Done`
structure and the index stores untagged, as the original's block layout and its addressing show them.

**Next:** the weight formula should explain other "calls where we inline" drafts: read `early` and `weighted`, work out
the frequency, and count the `for` loops ahead of the site.
