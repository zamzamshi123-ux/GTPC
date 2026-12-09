# A DWARF function-level local that we have in a block is usually an early return, and the rows' columns show it

Family: flow

**Symptom:** libGTASA's DWARF lists a local at function level that our matched source declares inside an `if` round the
rest of the body (or in a block of its own), and moving just the declaration to the function's top changes the bytes:
the scope sweep (#2939) found 43fdb0 98 bytes off, 585b20 123 and 6eb810 1416 that way, because the initialiser turns
into an assignment.

**Try:** read the rows' columns with `tools/lines.py --cols`. libGTASA's source is tab-indented and a column counts a tab
as one, so a declaration's row (`CVector posn = FindPlayerCoors(0);` at 746:17, `CVector playerPosn = ...` at 1555:23)
or a call's at column 2 is one tab in, at function level, while the test before it is too: the test returned. Written as
`if (!x) return;` with every declaration on its own line, 43fdb0, 585b20, 43f1f0, 707ca0, 70a040, 659990, 613180 and
613d60 match, and 6eb810 matches with its visibility block simply removed. When the rows put the test's first
statements two tabs in and the rest one tab in, the test's other arm returns: `if (chassis) { set-up } else { return; }`
matches 6b7f90 (CBike::FixHandsToBars), where Android's `if (chassis == NULL) return;` before the set-up is 2007 bytes off.
A local the DWARF puts in a block of its own after a `return false` (PedGroup's pedGroup, 4431) is an `else` round the
rest: it keeps the earlier test's copy of the return in line (5fce80, 5fd330, 5fc9b0). One false lead: in 6175d0
(BoneNode_c::ClampLimitsCurrent) libGTASA compiled the whole body away, so the block had no code and clang listed its
`angles` at function level; a local whose function has no rows inside its block says nothing about scope.

**A test's row at the function's depth works the same way (lds14, #3845).** The local doesn't have to be the clue. A
test whose row columns put it one tab in, where ours nests it a level deeper, is the first statement after an early
exit. Check for that before reading the extra depth as a block. `CStuntJumpManager::AddOne` (49cb40) had `p = NULL;
if (pool) p = New(); if (p == NULL) return -1;`. Its row 440 [5~ 6] is `if(!mp_poolStuntJumps)` at depth 1, and
`p_newStuntJump`'s decl_line (445) is the inlined CPool::New's call line. Row 447 [5] is `if(!p_newStuntJump)`. As
`if (!mp_poolStuntJumps) return -1;` followed by `CStuntJump *p_newStuntJump = mp_poolStuntJumps->New();`
(stuntjump.cpp:239-242), no hunk of ours alone is left, only `if(` layout. Same bytes. In
`CEventAcquaintancePedHateBadlyLit::AffectsPed` (4afa90) row 4938:5, the pCurrentEvent test, is at depth 1 where ours
has depth 2, so there's an early exit after the `b` test (4929:5) and the body is flat. That means restructuring the
whole body, so it's still a lead (`~/.cache/gtasa-pc/fm/lds14-result.txt`).
