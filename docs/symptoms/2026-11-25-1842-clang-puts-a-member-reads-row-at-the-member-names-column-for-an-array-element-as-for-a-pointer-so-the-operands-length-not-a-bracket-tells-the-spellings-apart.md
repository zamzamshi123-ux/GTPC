# clang puts a member read's row at the member name's column for an array element as for a pointer, so the operand's length, not a bracket, tells the spellings apart

Family: tools

**Symptom:** a libGTASA row for a member read sits a few columns into an expression, where an array element's `[`
would be, so the original seems to have read the member by index (`aSkidmarks[C].Type`) where ours reads it through a
pointer (`pSkidmark->Type`). unr2 read `CSkidmarks::Render`'s rows that way (libGTASA's skidmarks.cpp 452:23, 446:17,
449:18, 492:34) and called the switch it landed in #4148 a readable departure from libGTASA.

**Try:** count to the member's name. clang puts a member load at the member name's column
([11-20-0048](2026-11-20-0048-a-products-member-load-columns-give-its-operand-order.md)), and aud62 (#4150, 2026-11-25)
showed that holds for an array element too: with Android's r15c clang and acc.sh's flags (tiny cases in
`~/.cache/gtasa-pc/fm/aud62/col/`), a member read, its address arithmetic included, gets the column of the member's
name for `a[i].m` and for `p->m` alike, never the column of the `[`. At a depth of four tabs:

| spelling | column of the read |
|---|---|
| `switch (aSkidmarks[C].Type)` | 27 |
| `switch(aSkidmarks[C].Type)` | 26 |
| `switch (pSkidmark->Type)` | 24 |
| `switch(pSkidmark->Type)` | 23 |

So libGTASA's 452:23 is `Type` in `switch(pSkidmark->Type)`: the switch main has (skidmarks.cpp:149) is the original's
form, spacing aside. The two spellings differ by the operand's length ahead of the name (`aSkidmarks[C].` is 14
characters, `pSkidmark->` 11), so a read's column tells them apart once the column where the expression starts is
known.

Pin that start first. The original mixes `if(` and `if (` within a file, which moves every column after the keyword by
one ([11-16-1042](2026-11-16-1042-a-columns-depth-is-settled-by-a-neighbouring-call-and-a-loads-line-by-where-the-global-is-read.md)).
Render's two nested tests have rows at libGTASA's 446:6 and 449:7, each condition's first column straight after an
`if(` at two and three tabs, and their member reads at 446:17 and 449:18 are 11 columns on: `pSkidmark->`, not
`aSkidmarks[C].`. The switch is pinned by its keyword's row, libGTASA's 452:5 (four tabs): `switch(` starts the
expression at 12, so 23 is 11 on, where `switch (` would leave 10, which fits neither spelling. libGTASA's 492:21, 34
and 45 fit `255 *(pSkidmark->RemoveTime - ` the same way.

The same tiny cases confirm the column-count reading of the loop's test that unr2 relied on: an `&&` or `||` row
carries the compare of its left operand, at the operator's column
([11-14-1155](2026-11-14-1155-a-search-loops-exit-at-its-keywords-column-is-a-test-in-its-condition.md)), and
`Point == 0 || (Point == pSkidmark->NumPoints && ...` at depth 4 puts the `&&` at 54, as libGTASA's 501:54 does, where
`aSkidmarks[C].NumPoints` gives 57.

**Issues:** #2732 (closed by #4148): aud62 corrected the comment above `CSkidmarks::Render` (skidmarks.cpp:122-126) and
[11-25-1722](2026-11-25-1722-a-float-loop-with-as-many-indirect-loads-as-stores-stays-rolled-so-a-bound-read-through-the-pointer-can-replace-an-indexed-constant-store.md),
which had called the switch a departure from libGTASA.
