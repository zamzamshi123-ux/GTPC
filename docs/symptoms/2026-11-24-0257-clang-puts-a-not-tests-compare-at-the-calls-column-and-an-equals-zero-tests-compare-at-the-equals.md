# clang puts a `!` test's compare at the call's column, and an `== 0` test's compare at the `==`

Family: flow

**Symptom:** a test of a call's result against zero, such as `strncmp`, is written `if (!f(...))` in ours and could as
well be `if (f(...) == 0)`. cl 13 gives both the same bytes, and the rows of an r15c splice differ only in columns.

**Try:** read the compare's row. clang puts a `!` test's compare at the call's column and the call one column right
of the `!`. An `== 0` test puts the call at the condition's start and the compare (and a select built on it) at the
`==`. `cHandlingDataMgr::FindExactWord` (6f4f30) has, 12 lines in, the `strncmp` call at 291:7 and `cmp r0, #0x0` with
the `it eq; moveq r1, #0x1` select at 291:39 (re-read). That is the `==` of `\t\tif (strncmp(szLine, szKeyword, len)
== 0)` exactly: the call at :7 and the 31-character call ending at :37. A `!` form puts the call at :8 and the compare
with it. Written `if(!`, the call is at :7, but the compare goes to :6. aud39 (#4002) changed the line
(handlingMgr.cpp:59). The exact splice gives 148/148 bytes and the same lists, and every row on that line now matches.

Pair the rows by code offset, as for operand order
([11-24-0257](2026-11-24-0257-pair-a-lines-rows-by-code-offset-an-inversion-is-operand-order-and-an-operator-nearer-the-start-than-the-left-operands-shortest-spelling-puts-the-operands-the-other-way-round.md)):
the compare's column is the evidence, and the call's column alone can't tell `!f(` from a spacing difference.

**The same holds for a plain operand, and a row only libGTASA has rules a spelling out (neg, #4022).** neg spliced
every accepted cl 13 function mapped to libGTASA word for word into Android's file and respelled each zero, null or
false test one at a time. With clang, `if (x == NULL)` puts the operand's load and the `cbz` both at the condition's
start, and `if (!x)` puts the branch at the `!` and the load one column right. `CIdleCam::ProcessTargetSelection`
(517870) has `ldr r1, [r4]` at 2815:7 and `cbnz r1` at 2815:6, which is `\tif (!pTarget)` (Camera.cpp:1148). In an
`||` chain the later columns move with the length too: line 2761 loads `pTarget` at :9, branches at the `||` at :17
and calls `IsTargetValid` at :21, which is `\t\t\tif (!pTarget || !IsTargetValid(pTarget))` (Camera.cpp:1113), where
`pTarget == NULL ||` put them at :24 and :28. A returned compare works the same way: `CConversations::
IsConversationAtNode` (43b000) has on line 491 only the operands' loads at :24 and :40 and the `strcmp` call at :10,
with the `cmp`/`moveq` on the call's row. `\treturn !strcmp(` puts the call at :10, while `== 0` would give the compare
a row of its own at the `==` (conversations.cpp:837). neg changed 66 tests in 35 files, all toward `!x` and one
`PlayerStrength != 0` toward a bare test, with the same bytes. 22 sit on libGTASA's columns exactly and 44 at one
offset for the whole line, mostly -1 for the original's `if(`.

Pair the rows in both directions. A row libGTASA has that a spelling doesn't give rules that spelling out:
`CSprite2d::IsVertexBufferEmpty` (727390) has the load at 315:10 and a compare row of its own at 315:27, which
`return !nextBufferVertex;` lacks. `return (nextBufferVertex == 0);` and a doubled space both fit, so ours,
`return nextBufferVertex == 0;`, stays (sprite2d.cpp:111). Only respellings that drop a literal were landed: the rows
can't tell `0`, `NULL` and `false` apart, so `!x` to `x == 0` is never settled this way. Where both `== 0` and
`== false` fit (`CRenderer::ProcessLodRenderLists`, `CEntity::IsVisible`'s second test, `GetNearestCarDoor`'s `!iDoor`
against `(iDoor == 0)`, a line with one row), the line was left alone. lds23 (#4048) went through those leads again
and settled none. aud42 (#4047) re-read all 66 by code offset. In Population.cpp's `IsCorrectTimeOfDayForEffect` the
gap rules out only `== 0`, as libGTASA's function is 17 lines against our 9. neg's scanner is
`~/.cache/gtasa-pc/fm/neg/kit/negscan.py`, and its leads are in `fm/neg/leads.txt`.

**The load-to-branch distance tells the three spellings apart, whatever the indentation (lds24, #4051).** On one line,
`x == 0` puts the operand's load and the branch at the same column, `!x` puts the load one column right of the branch,
and `0 == x` five right. `CTaskComplexFollowPatrolRoute::CreateFirstSubTask` (670e20) has `ldr r0, [r4, #0x1c]` and
the `cmp`/`beq` both at TaskGoTo.cpp:6393:8, so it's `if (m_pRoute->GetSize() == 0)` (TaskGoTo.cpp:3716), changed
from our `0 ==`. The literal is still our text's: the rows can't tell it from `NULL` or `false`, and `<= 0` and `< 1`
change r15c's bytes. Its sister `GetSubTaskType` (670a70) loads at 6227:11 and branches at :8, three columns apart.
That rules out `== 0` and `!` and fits `0 ==` up to spacing, so our `if (0 == m_pRoute->GetSize())` stays
(TaskGoTo.cpp:3573).
