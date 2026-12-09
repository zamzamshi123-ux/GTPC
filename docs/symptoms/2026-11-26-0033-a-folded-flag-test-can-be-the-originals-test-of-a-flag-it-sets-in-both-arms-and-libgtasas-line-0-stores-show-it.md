# A folded flag test can be the original's test of a flag it sets in both arms, and libGTASA's line-0 stores show it

Family: flow

**Symptom:** cl 13 lays a function's blocks out as the original only with an always-true local test and a `goto`
(`bool bTrue = true; if (bTrue) ...`, `goto Script;`). The test leaves no code, but its edge moves a store and a call
next to the block they follow in the exe. `CRoadBlocks::GenerateRoadBlocks` (4629e0) was matched that way (FAKEMATCH
#3175). Android's text, with the true store next to the batch and no flag test, gives other bytes.

**Try:** compare the line-0 rows instruction by instruction. Compile Android's file with r15c. When the code is the
same as libGTASA's, list the instructions where one side has a line-0 row and the other a real line (r4c's
`~/.cache/gtasa-pc/fm/r4c/kit/l0.py MANGLED OBJ`). In GenerateRoadBlocks only seven instructions differ. They are
exactly the two stores to `bGenerateDynamicRoadBlocks`, at +0x86 (`strb r3`) and at +0x168 (`strb r4` and the `b` to
the script block), which libGTASA has on line 0 and Android's text has on lines 91 and 218 of its file. clang 5 gives
an instruction merged from two source lines line 0
([11-14-0243](2026-11-14-0243-a-line-0-row-on-plain-code-is-two-copies-clang-hoisted-or-merged.md),
[11-23-1817](2026-11-23-1817-a-store-or-call-on-a-libgtasa-line-0-row-is-copies-merged-so-the-original-wrote-it-more-than-once-and-if-a-or-b-x-k-is-two-arms.md)).
These two stores get it when the flag is set in both arms of the outer test and the batch and node loop then run
under `if (bGenerateDynamicRoadBlocks)` (main's roadblocks.cpp:868-884). clang sinks the two stores into the flag's
test, threads it, and splits them back with merged locations. With that text, r15c gives 685 instructions, the same as
libGTASA's except for literal-pool words, and no line-0 mismatches. The goto form, a brace-less else, and the true
store after the loop give none of these line-0 rows, and the last one changes the code too.

cl 13 knows the flag on both paths, so it folds the test (cfa's class T, a test of a value it has just stored), and the
threaded edge lays the code out as the original. r4c landed it in #4158, and `bTrue` and the goto went. aud67
re-derived it: Android's text has 7 line-0 mismatches, the landed text 0, and the objects' code is identical. The
line-0 rows' columns (`0:25` right after `189:25`, `0:3`) are left over from the row before and say nothing. Only the
line 0 is evidence. The line count agrees too, though it is the weakest evidence: libGTASA has 14 lines from the
`InOrOut` loop (172) to `Batch` (186), and Android's form has 5.

So a folded test that steers the layout can be the original's own test of a flag it has just set. Look for a stored
value that the original tests again after the arms join, before calling such a test an invented one.

**Where a folded operand stays a tag.** A folded leading `&&` operand leaves no row ([11-26-0033
conventions](2026-11-26-0033-where-r15c-puts-each-constructs-row-the-column-conventions-round-4-calibrated.md)), so the
rows allow one but can't name it. `CPed::PositionPedOutOfCollision` (5e0820, #2303) now has its two always-true operands
on the one-line comparison that libGTASA's rows show: the condition starts at 1247:8 (libGTASA's Ped.cpp), all five
inlined calls are on 1247, and the body is at 1249:19. Before, it had an extra nesting level, which put them at 9 and 20
(the comparison is main's Ped.cpp:479-481). The tag stays, because what the operands were is unrecoverable.
`CProjectileInfo::Update`'s `if (true && CGeneral::GetRandomNumberInRange(0, 100) < 10)` (738b20, #2820) matches and
fits 849:11 with no level, but only an unnamed constant fits there. A local `const bool` would leave a DIE with a
`const_value`, and Update has none. So it is still a steering test, and it wasn't landed. Removing a `{ }` level ahead
of a function-local static also renames the static, because its decorated name carries the block's scope number
(`?D@?HH@??Update@...`), so config/data's rows change with it (r4c, aud67).
