# A search loop's exit at its keyword's column is a test in its condition, not an if and break

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.

Family: loops

**Symptom:** a search Android writes as `for (i = 0; i < 32; i++) { if (a[i].x == k) break; }` only matches on PC as a
`while` (cl inlines a call further down after the `for`, as its increment leaks frequency: 2026-11-14-1115), and the
line table seems to say `for`, as the increment and compare rows are on the loop's header line.

**Try:** read which column the exit branch is at. Under r15c, a `for` or `while` with an `if ... break` body puts the
`beq` out of the loop at the `if`'s column on the body's line and the latch compare at the keyword's; with the test in
the loop's condition (`while (i < 32 && !(a[i].x == k)) i++;`, or the same as a `for`), the `beq` is at the keyword's
column, the step at the `<` and the compare at the `&&`, and a `for`'s `++` has no row of its own. In
`CSkidmarks::RegisterOne` (720930) libGTASA has 598:2 / 598:12 / 598:32 and 704:3 / 704:11 / 704:30 (each loop's
exit at its keyword), and the second loop's `C++` on its own line, 706:5, so that one is a `while` whose body is
`C++;`. Both written as `while (C < 32 && ...) C++;` the function matches with no FAKEMATCH (#1803's skidmarks spot),
where Android's `for`s with a break inline `IsSphereVisible` (0x5bd bytes against 0x590). The first loop's rows are
the same for a `for` with the test in its condition, so its columns (the `<` at 12, the `&&` at 32, against 11/16 for
`while (C < 32 &&` and 16/21 for `for (C = 0; C < 32 &&`) and cl's verdict are what say `while`. Both bounds are a
16-character name in the original, not `32` (704:11 to :30, 714:24 to the `++` at :48).
