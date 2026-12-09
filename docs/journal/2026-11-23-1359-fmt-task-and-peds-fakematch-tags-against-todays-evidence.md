# 2026-11-23: src/Game/Task/ and src/Game/Peds/ FAKEMATCH tags against today's evidence (fmt)

**Job:** every open FAKEMATCH tag in src/Game/Task/ and src/Game/Peds/: find the original's form with evidence and land
it where it keeps the bytes and adds no invented form.

**Landed:**
- **CTaskComplexEnterCar::GetCameraAvoidVehicle (63a690), #3818's first row.** The tag read libGTASA's jump table
  (1990:2) as Android's switch. The rows fit an `||` chain one condition a line instead: the test is on 1990 and the
  vehicle's return on 2006, 16 lines on for 16 types. A switch with its brace and 16 case lines puts the return at
  +18, as Android's text does (226 to 244). PC compares the types one by one in an unsorted order, and cl 13 sorts a
  switch's cases into a tree, so PC's test can't be a switch. With libGTASA's early returns (1981:5, 1984:5) and
  nSubTaskType at function scope (1987:21), the chain matches. bAvoid goes. line-diff leaves one column: r15c puts
  the chain's row at another column of 1990 (60, not the keyword's 2), with the `||` at either end of the lines.
  Kept as an RV note.
- **CTaskComplexUseMobilePhone::MakeAbortable (634930), #3818's second row.** The tag had a return in every branch
  where libGTASA has `bool rt = false;` and `rt = ...` (5950:20), and that form was 241 bytes off. Read by its
  columns, the pause test on 5961 is a plain `if` at depth 1 (5961:5 is the keyword's column; an `else if` puts it
  five on), so the immediate block ends in its own `return rt;`. The pause block returns true itself. rt's DIE in
  libGTASA is `DW_AT_const_value (0)`. An r15c compile of this text gives the same, and Android's `rt = true;` gives a
  location list with a const 1 range. The stores follow libGTASA's rows: bUsingMobilePhone on 5953 (`=` at 39),
  bDontAcceptIKLookAts on 5954 (43), the other way round from Android's text. Android's `iPriority` argument matches
  too, so the constant the tag kept is gone. The form matches, and the whole file still matches.

**Tried, not landed:**
- CTaskSimpleFight::ChooseAttackPlayer (624710, #3818): libGTASA's rows put the store at 1644 and the one
  `return nChosenMove;` at 1647:2, with no return in the store's block. PC gives the store an epilogue of its own,
  after `mov ax, bp; jne` to the shared one. Android's tail is still 23 bytes off from +1ac.
- CPed::PreRenderAfterTest (5e65a0, #3818): with Android's pTaskLeaveCar/pTaskDragPedFromCar it's 2 bytes off at +233,
  in the shadow's distSqr. The x pair's two TheCamera.GetPosition() copies come out in esi/eax, where the original has
  eax/esi. The function's other locals are the DWARF's, except the splash's hoisted pos/vel (cl needs them hoisted:
  Android's in-loop pos and RwV3d vel are 491 bytes off), so no other backed local is left to move the numbering.

**Learned:**
- A jump table in libGTASA doesn't mean a switch in the source: clang 5 turns an `||` chain of equality tests into
  one. Count the lines between the test and the first statement after it to tell them apart. A switch needs its
  brace and one line per case label.
