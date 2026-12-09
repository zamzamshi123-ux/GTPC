# The locals count is the function's own, inlined copies' locals included, and not the file's symbol numbering

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-14.

Family: locals

**Symptom:** a draft (or a FAKEMATCH) that only matches with N unused `int32 nUnused = 0;` locals (docs/symptoms/
2026-11-13-0128-*, -0207-*). Measured on `CCarCtrl::PickNextNodeToFollowPath` (427740, FAKEMATCH #2104) and its two
siblings PickNextNodeToChaseCar (426ef0) and PickNextNodeRandomly (42de80) in carctrl.cpp:

- The 15 locals match wherever they sit in the body: at the top, after the other declarations, or inside the last
  `if` block. In an otherwise empty `{ }` block they do nothing, and uninitialised or `static` ones do nothing.
- 14 `extern int` declarations ahead of the three functions change none of them, and the logging compiler's
  `constants` block for 427740 is the same with and without the locals: it isn't the mod-64 symbol buckets
  (docs/decompiling.md "Symbol numbers"). The allocator log differs: same-priority live ranges come off in another
  order (other node ids), so it's the allocator's tie-break.
- A local inside a header inline counts once per inlined copy: `CPathNode *p = &pNodes[...]; return p;` in pathfind.h's
  FindNodePointer takes 427740 from 126 normalised instructions to 15 and 426ef0 from 166 to 95, as two unused locals
  do. A result local in nine other shared inlines (GetCoorsX/Y, the address classes' GetRegion/GetIndex/==/!=,
  IsRegionLoaded, GetRandomNumber, GetRandomTrueFalse) matches none of the three.

**Try:** when a locals-count hit has no Android local behind it (helpers/ddiff/ddiff.py lists Android's locals the
draft and its same-file helpers dropped), look at the inlines the function uses many times: a local, or a different
inline level, in one of them moves the count by the number of copies. A pad of declarations won't stand in for it.
Splitting a class-type local (`CVector v; v = ...;`) acts as a count too (5f3dd0's second vDir alone 367 -> 288;
6513a0's Matrix 81 -> 48 normalised with more stack offsets), so a split that helps at one of two twin sites isn't
the original's form.
