# rsw12's sweep classes over-report: "line 0" is the first row's line, "order" flags come from Android's inlined callees, and `e=[]` is no list, not no location

Family: tools

**Symptom:** rsw12's sweep (#3991, `~/.cache/gtasa-pc/fm/rsw12/`) splices every function's text word for word into
Android's file, compiles it with r15c and sorts each byte-identical function's residuals against libGTASA into
classes. A class lists far more functions than any form fixes.

**Try:** read the splice rows before working a class. The passes that worked the classes found these artefacts:

- **LINE-0 (l0m, #4015).** `ana.py` stores a row's line relative to the function's first row, so a row on the first
  row's own line also reads as "line 0". The 140 LINE-0 functions were mostly one-line or `{`-on-the-signature originals
  (FindMaxNumStoredCarsForGarage, IsPedInControl, ComputeTargetDoorOppositeToFlag, ReleaseOneMissionTrain, IsGarageOpen,
  GetCarPitch, FindSpeedMultiplier), destructor epilogues, header inlines and switch tails. That is layout, not merged
  copies, and tal (#3964) and tal2 (#3971) had already swept the real line-0 runs.
- **ORDER (ord2, #4012).** 173 of the 267 functions had no inversion among rows on the function's own lines. Their
  flag came from inlined same-file callees, which the splice compiles from Android's text and not ours, or from
  multi-line expressions. ord2's `ordx.py` keeps only the inversions inside the function's own line range. Of the 94
  real ones, 89 were constructors
  ([11-24-0257](2026-11-24-0257-a-constructors-mem-initializer-stores-keep-the-lines-theyre-written-on-so-libgtasas-store-lines-give-the-lists-order-and-stores-above-the-brace-row-are-a-list.md)).
- **Missing locals (lcl, #4008).** The sweep records only location LISTS, so a local with one location expression
  (`DW_OP_reg0 R0, DW_OP_plus_uconst 0x4`, an `fbreg`) shows as `e=[]`, the same as a local with no location.
  lcl's `kit/sweepw.py` records those as `['X', ...]`. pvl2's `pan.jsonl` tells them apart too (`k` is `loc` or `-`).
- **LOCATION LISTS (llx, #4013).** Splice Android's own text first (llx's `kit/sweepA.py`). About 130 functions'
  lists differ even with Android's text, so no statement form Android supplies fixes them, and 26 functions' text
  already equals Android's, so the difference comes from mobile's callees or revision, not the caller. In
  `CDirectory::ReadDirFile` and `CPlayerInfo::KillPlayer`, Android's text reproduces the lists only through its mobile
  callees and types (`ReadEndian`, `GxtChar`).
- **Operand order and expression columns (opx, #4020).** This is the biggest class, 3,166 functions, and most of it is
  spacing or a name's length. Pair the rows by code offset and keep a line only where one rewrite fits
  ([11-24-0257](2026-11-24-0257-pair-a-lines-rows-by-code-offset-an-inversion-is-operand-order-and-an-operator-nearer-the-start-than-the-left-operands-shortest-spelling-puts-the-operands-the-other-way-round.md)).
  Of 9,348 lines with row pairs, 81 proved an order.

Each pass's kit and table is in `~/.cache/gtasa-pc/fm/<pass>/` and `<pass>-result.txt`.
