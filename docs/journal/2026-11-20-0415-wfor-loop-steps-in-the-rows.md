# 2026-11-20: wfor, #3296's W class: where libGTASA puts the loop's step

**Done:** #3138 and #2448 come off. Both loops' steps are body statements in libGTASA's rows, not header increments, so
our `while`s are the original's form. Only comments change. Splice compiles of Android's file with r15c (vdep's kit)
told the forms apart (symptom 2026-11-20-0415):
- #3138, `CGrassRenderer::DrawTriPlants` (5dad00): the outer loop's one step (2cd6b2) is at 242:3, the keyword's column
  on the loop's line. Android's `for` gives its step the `++` column, a single step at the end of the body (with the
  rest under `if (dist <= farFadeLimit)`) keeps its own line, and only the two steps (far arm, end of body) merge into
  the keyword's column. A step-less `for` gives the same rows. fm-3138's journal (2026-11-18-2004) read the row as
  leaning to Android's `for`: its line does, its column doesn't.
- #2448, `ProcessCommands1100To1199` (48a320)'s pickup loop: the index step is at 4746:16, `PickupIndex++;` at the
  body's four tabs, 12 lines below the test (4734). 4734:80, read earlier as the `++`, is the compare. The test's `<`
  is at 4734:25, too early for an init in a `for` header, and the compare at :80 is past the index test as an `&&`
  puts it (the splice gives a `break` or a lone test the keyword's column).

**Left:**
- #2181 (`CPedPath::CalcPedRoute`): the sector loops' steps are at 98:45 and 100:46, their headers' `++` columns, so
  they're `for`s with increments, and those alone weigh the eight calls at 61/67 (inlw). The aDistList clear's step is
  LSR's pointer at 163:18 (the `<` of `for (C = 0; C < 416`), so the rows can't say where `C++` was. Nothing in the
  loops' spelling can pay for the sector loops' leak.
- #1803's two parts (replay.cpp, osw.cpp) have no libGTASA rows: libGTASA has neither function.
