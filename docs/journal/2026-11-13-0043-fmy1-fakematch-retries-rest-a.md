# 2026-11-13: FAKEMATCH retries, the rest of the open list, part A (fmy1)

**Done:** went through `nearmiss/fm-restA.tsv` (52 issues), skipping issues filed by others in the last day (#1893,
#1973, #2012, #2035, #2062), pads, static helpers and tools (#2086, #1602, #853, #457, #438, #967, #1032, #1525, #775,
#533), count-fragile #1157, and units our open PR #2019 touches (Renderer.cpp #808, Vehicle.cpp #1163). Eight closed, no
code generated differently anywhere:

- Explained by the asm, tag removed (new symptom 0042, cl doesn't add a store or an op the source lacks): #1011 (a second
  store of -100 on the no-flat-tyre path), #1051 (`or dl, 1` is an |=), #887 (the extracol path cross-jumps to the
  flag's `= 0` store before the loop; the /J half went with #2091), #925 (`dec ecx; jne` on a copy is a switch's
  dispatch), #1400 (cl keeps the two initialising stores in source order, loop's first).
- A named local, by #2093's stored-and-pushed shape: #994 (TurnBody's heading), #703 (Trailer's angle: a fresh
  `float fAngle = PropRotate;` now matches, where it didn't on 2026-11-11).
- #873: ComputeTargetPoint takes Android's `FromAdd(vOffset, pos)` with the offset's components stored one at a time
  (#2090's constructor-argument order); cl folds the `+ 0.0f`, so z is copied. Its other two parts were already done.

**Tried, not fixed:** #1261 (DotProduct in Fire's riot block: Android's call either way round, a Forward local or
reference, the local declared earlier, `dot` declared first, the call inside the test are all 6 bytes or worse; only
the written-out sum matches, and also as `x + (y + z)`), #942 (Android's temporary is 113, `CVector vecResult =
CMatrix(...) * In;` and a named matrix at function scope ~102; the original reloads the matrix with lea after loading
`In` into eax, so the constructor's returned this isn't used), #1095 (Android's form is 0x350 against 0x360).

**Learned:** before retrying a FAKEMATCH, check whether the asm executes the workaround's statement itself (a second
store, an `or`, a cross-jump to a store, a switch's dec chain): cl doesn't invent any of them, so the statement is the
original's. Where the asm only shows a side effect (a removed dead store, an EH state, a register choice), it isn't.
