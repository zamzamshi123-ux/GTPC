# A loop's step at the keyword's column is two body steps merged, not a header increment

Family: loops

**Symptom:** libGTASA has a loop's counter step (`adds rN, #0x1`) on the loop's header line, so the loop reads as
Android's `for (...; i++)`. But a `for` with an increment always leaks its loop's frequency in cl 13 (11-14-1150), and
the original's inline verdicts or induction pointers look like a `while`'s. Check the step's COLUMN as well as its line.

**Try:** splice the loop forms into Android's file and compile with r15c (vdep's kit), then compare the step's row with
libGTASA's. r15c gives a header `i++` the `++`'s column on the header line. A single step at the end of the body keeps
its own line. Two steps (one before a `continue`, one at the end of the body) are merged into one, which takes the
loop keyword's column on the header line. A step-less `for (i = 0; i < n;)` gives the same rows as a `while`. A pointer
that LSR makes for the loop steps at the test's `<`, and the compare is at the `&&` when the index test is its left
operand (the keyword's column for a lone test, a `break`, or a test on the right of the `&&`). Two tags came off this
way (wfor):
- `CGrassRenderer::DrawTriPlants` (5dad00, #3138): the step is at 242:3, the keyword's column. Android's header step
  would be at its `++` (column 51 in the splice), and Android's single body step at its own line. So TriIdx is stepped
  in the far test's arm and at the end of the body, as our `while` does.
- `CRunningScript::ProcessCommands1100To1199` (48a320, #2448): the index step is at 4746:16, the `++` of a
  `PickupIndex++;` at the body's depth, 12 lines below the test (4734). The test's `<` is at :25, too early for a
  `for` header's init, and its compare at :80, so something follows the index test. The row that 11-14-1115 read as the
  `for`'s `++` (4734:80) is the compare's.
`CPedPath::CalcPedRoute` (453690, #2181) has real header steps: 98:45 and 100:46 are the `++`s of the two sector loops.
