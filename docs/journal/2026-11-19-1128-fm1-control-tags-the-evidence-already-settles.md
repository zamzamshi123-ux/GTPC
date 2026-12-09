# 2026-11-19: fm1, three Control tags the evidence already settles (#2129, #2758, #3153)

**Done:** part of a pass over the FAKEMATCH cleanup issues whose tags are all in src/Game/Control. Three tags go, with no
change to the compact exe's bytes:

- **#2129** (`CCarCtrl::GenerateCarCreationCoors2`, 424210): the store before `CurrentNode = NewNode` is now a plain
  comment. libGTASA's rows allow either order (the store is 560, the copy has no row, 559 and 561-564 each leave a spare
  line; solo4), the DWARF has no location for either node (solo18), and only the store-first order gives the compact
  exe's registers (1045 bytes otherwise, docs/symptoms/2026-11-13-0459). Nothing in the text is invented: it's the one
  order of two plain statements that the bytes allow, as zsrv's triage (class A) said.
- **#2758** (`CCarCtrl::PickNextNodeToChaseCar`, 426ef0): `ClosestCandidate.SetEmpty()` in the orientation arm is the
  original's statement, as cl 13 adds no store the source lacks (docs/decompiling.md, "Statements the asm shows"): the
  arm stores a word -1 to the region (4271c7), which is SetEmpty's code, where `= EmptyNodeAddress` (a dword) and
  `= CNodeAddress()` compile otherwise. libGTASA has no row for it because ClosestCandidate already holds -1 from its
  constructor on that path, and clang drops a store it can prove redundant, rows and all ("Tests clang drops"). Its three
  matching places (after TargetOrientation, Neighbours or ClosestNeighbour) give the same bytes and sit in 5896-5902,
  which have no rows, so none is contradicted.
- **#3153** (`CPathFind::FindNextNodeWandering`, 451b70): the ternary `FAKEMATCH_Max` helper is gone and the call is
  Android's `CMaths::Max(...)` again, so the function goes back from `dual` to `equivalent`, as the issue says to if no
  form keeps `CMaths::Max` and gives Steam's x/y load order. Measured with `dual.py` (VC10 and the Steam exe are in
  deps/ here), all `CMaths::Max` and cl 13 `equivalent` unless said: Android's text; the compare's sides swapped (cl 13
  differs too); a `(float)` cast on Width; brackets round GetCoors(); `CVector(CurrentCoors) - ...`; `CVector(... - ...)`;
  the whole compare bracketed; `!(... <= ...)` (cl 13 differs too). VC10 differs from Steam's 4557c0 in every one. The
  inlined Max is confirmed in libGTASA's rows (Maths.h 223:9, 224:3 in this function). `try-func.py --equivalent`
  recorded it, and `make-patch.py` wrote config/dual-patch.csv and the patched exe's sha256 again (194 dual patched in,
  10 more through the pass).

**Next:** the other Control issues are in the PR's notes and the issues' comments.
