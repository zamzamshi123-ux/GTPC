# A merged if-chain keeps its first compare with the operand's load at the condition's column, a switch splits the two, and line 0 for the later compares shows neither

Family: flow

**Symptom:** libGTASA compares one variable against several constants, the first compare on a real row and the rest
on line 0. clang turned the chain into one dispatch, and cl 13 gives the same bytes for an if/else-if chain and a
`switch`, so the build can't tell you which one the original wrote. Reading the line-0 compares as the mark of a merged
if-chain is wrong: a real switch puts them there too.

**Try:** compare the first compare's column with the operand's load, not the later compares' lines. clang merges an
if/else-if chain on one variable, or an `||` chain of equality tests, into a switch. lds20 (#3976) and swm (no PR) found
what each source form leaves:

- **A merged if-chain** keeps the operand's load and the first compare together, at the first `if`'s condition column.
  The later compares are on line 0 at that same column. `CCarCtrl::GenerateOneRandomCar` (430050) has `ldr r4, [sp,
  #0xe8]; cmp r4, #0x1; beq` on 1211:13 and `cmp r4, #0x3; bne` on 0:13 for its EXECUTIVE/POORFAMILY test. That's the
  pattern of our if/else-if (carctrl.cpp:868-871): lds20's splice of it puts the same two compares at :11 and 0:11,
  two columns left of libGTASA's in the same pattern, so it stays. Android writes a switch, which would put the compare
  at the keyword, left of the operand's load. lds20 left the if-chain as it was.
- **A real switch** puts the operand's load at the operand, 7 right of the keyword for `switch(` and 8 for `switch (`,
  and the first compare at the keyword. It puts every later compare on line 0 at the keyword's column too. swm checked
  all 354 of our switches whose libGTASA group has that layout, and none keeps a second compare on the keyword's line.
  A jump table puts its bias and bounds check (`subs`/`cmp`) at the keyword and its `tbb`/`tbh` on line 0.
  `CTaskComplexKillPedOnFoot::ControlSubTask` (626260) loads `m_pSubTask` at 5631:17 and calls `GetTaskType` at :29.
  Its first compare is at :10 and the next (`cmp r0, r1` against 0x2bf) at 0:10. GenerateOneRandomCar's cops switch
  loads `CarRating` at 1165:15 and compares it with 0x18 at :7, and the next compare (`cmp r0, #0xd`) is on 0:7.

So the test is where the first compare sits against the operand's load. The same column means an `if` condition. A load
7 or 8 to the right, or in a header, means a `switch` keyword. When the operand is already in a register and there's no
load, look at the first arm's body: left of the compare's column for an `if`, right of it for a `switch`.
`CControllerConfigManager::GetIsMouseButtonDown` (52ef30) has `subs r0, r1, #0x1; cmp r0, #0x6; bhi` at 3247:5 and
the `tbb` on line 0, and the first case's body is at 3250:9, to the right. The function is indented with four spaces,
so 5 is the keyword's column at depth 1 (4d+1), and an `if` there would put its body to the left of its condition. In
mixed-indentation Task files, a column of 5 at depth 1 fits both a tab-indented `if(` condition and a 4-space keyword,
and only the body's column decides. swm found the MakeAbortable family to be if-chains and the `CreateSubTask(
iSubTaskType)` family to be switches, as ours already are.

`||` chains on one variable merge the same way. In a condition split over lines, the merged compare takes the column
of the continuation line's leading operator, as a two-test `||` does
([11-23-1635](2026-11-23-1635-a-compare-at-the-switch-keywords-column-is-a-one-case-switch-when-the-operands-load-or-the-case-bodys-row-three-lines-down-confirms-it-a-braced-arms-closing-brace-puts-a-locals-select-there-too.md)'s
swi2 round). rvs (#3980) found the jump table version of this in `CTaskComplexEnterCar::GetCameraAvoidVehicle` (63a690),
whose sixteen tests of `nSubTaskType` became a table. Its `sub.w r2, r1, #0x2c0; cmp r2, #0x74; bhi` is at 1990:2, the
line after the `if` (1989 has no row of its own). That is the first `||`, at the `if`'s own column plus one. The `tbb`
is on line 0, the return on 2006:10 and the closing brace on 2010:1. Leading `||` lines and a braced return give those
rows, and rvs landed them in place of the RV note (TaskCar.cpp:233-251), with the same bytes. A trailing `||` puts the
table at :57.

swm swept every accepted cl 13 function's dispatch groups that cov pairs with libGTASA: 1,012 groups in 753
functions. None of our switches has a merged if-chain's layout. Seven looked like it at first, but they're jump tables
on a register operand in space-indented functions, with their case bodies to the right of the compare. None of our
if-chains has a real switch's layout either, apart from sites already worked or explained: GenerateOneRandomCar's 1165
(swi2), GetCameraAvoidVehicle (above), IsEntityPointerValid (a switch on both sides, a false hit) and
ScanToGrabSectorList's 3239 and 3289, which carry RV notes. Three hits are leading-operator continuation lines, not
switches, and were left as leads for layout:

- `CAEPedAudioEntity::Service` (4e2ee0): a merged compare (`cmp r2, #0x9`) at 454:2, the start of a continuation
  line below 453;
- `CPhysical::ApplyCollisionAlt` (544d50): `cmp r1, #0x5` at 2761:5, the continuation line of a bike-and-status test;
- `CTaskSimplePlayerOnFoot::PlayerControlZelda` (6883d0): one `if` with leading `&&` lines from 1520 to 1523, whose
  camera-mode `||` chain is the jump table at 1524:2 (`subs r0, #0x7; cmp r0, #0x2c; bhi`). lds21 (#4000) has since
  made it one test, the camera modes joined to the jump test's condition (TaskPlayer.cpp:1316-1324). What showed it was
  the body: ClearWeaponTarget at 1530:15, one tab shallower than a nested `if` would put it, and AddTaskPrimary at
  1534:53 and :57. A body row a tab shallower than a nested test puts it, with a leading `&&` line before that test,
  means the test is part of the outer condition. The splice then gives the camera loads at :30, :5 and :41 (they were
  :34, :9 and :45), and leading against trailing `&&` is layout.

swm's kit and outputs are in `~/.cache/gtasa-pc/fm/swm/` (`kit/scanm.py`, `view.py`, `rows.py`, `README.txt`;
`scanm.tsv`). lds20's #3976 body says that a real switch splits the load from the compares, while the merged chain
puts "the rest on line 0". Both are true, but the line-0 part doesn't tell the two apart, which swm's sweep showed.
