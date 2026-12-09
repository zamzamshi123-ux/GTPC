# 2026-11-13: World.cpp's line-of-sight drafts (ch6)

**Done** (#174): nothing accepted; two drafts are closer and say what's left.

- `CWorld::GetIsLineOfSightClear` (56a490, 4,432 bytes): from 2167 bytes to 9. The column loop's `if` is
  `NextYTile > CurrentYTile`, as the first column's already was, where Android has `CurrentYTile < NextYTile`. That
  keeps the descending loop's entry test, and every register and slot of the diagonal walk followed. What's left is one
  x87 scheduling difference where the walk starts: the original stores the status word of `vecEnd.x > vecStart.x`
  before it loads DiCo's denominator, and cl after.
- `CWorld::ProcessLineOfSight` (56ba00, 5,088 bytes): still far (2850 bytes), but its first 0x27c bytes now match (they
  stopped at 0x89), with one `LoopYTile` for each arm of the diagonal walk in place of one for each `for`. Its comment
  lists what the original has that no form tried gives together: both loops' entry tests kept, CurrentYTile and the
  loop's Y tile in one memory slot, NextYTile in ebp.
- `CWorld::TestForBuildingsOnTopOfEachOther(CPtrList &)` (563950): read and left as it is. Its comment already has the
  two forms that bring the dead stores back, and neither is code anyone would write.

**Learned** (docs/symptoms/2026-11-13-0437-*): after `if (a < b)` cl drops the entry tests of `for (i = a; i <= b;)` and of
the else arm's `for (i = a; i >= b;)`; after `if (b > a)` only the first; with the loops running on `a` itself, neither.
So the entry tests that are left say how the `if` was spelt.

**Decided:** ProcessLineOfSight keeps Android's loops (a LoopYTile copy), not the form that keeps both tests, as that one
moves CurrentYTile into ebp for the whole walk and matches less.

**Next:** the status word's place is the same difference in both functions, so whatever fixes it in
GetIsLineOfSightClear finishes that one. The scheduler's log has the denominator's `fld [edi]` ready a cycle before
`fnstsw`; the original's order needs it three cycles later, after the numerator's `fsub` has its result.
