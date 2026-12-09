# 2026-11-13: the 40 closest drafts triaged by the stage that decides them (tri)

**Done:** a fresh rescan of the 132 game drafts not named in an issue comment in the last 6 hours (the ranking is in
the helpers' nearmiss folder, `triage.txt`), then for each of the 40 closest the first difference read against the
logging compiler's lines (inliner, colour, x87, sched, blocks, commute) and a one-line note on top of its comment.
`CTaskComplexSunbathe::CreateFirstSubTask` (639cb0) already matched on main (a header change since its last pass) and
is accepted. 470510 (`RemoveFromResourceManager`) differs only in SecuROM-rewritten bytes, but `--equivalent` refuses
the `push eax; mov eax, -1; cmp esi, eax; lea ecx, [ecx]; pop eax` form: a case for the tools.

**Learned:** of the 40, the deciding stage is: stack slots no stage logs (7: 44e790, 4c9680, 6a8c00, 566140, 6ffbb0,
5f8900, 70fae0's frame), the allocator (9, three of them the raster wrappers' callee), operand order (4: 66ebe0, 6098f0,
5f5a30, 6997e0), the scheduler (4, one a capped region: 710d50), block layout or the optimiser's threading (3: 5618d0,
5ef710, 6e7d40), the x87 allocator (1: 6d05e0), inline cost (1: 541290), a real source or front-end difference (9), crack bytes (470510) and none (639cb0).
Operand order is the one stage where the log gives an exact count: 6997e0 and 66ebe0 both matched with the predicted
number of extra temporaries (symptom 2026-11-13-0630), though the natural code behind them wasn't found.

**Next:** the natural source of 4+ temporaries ahead of CCover::Update's vehicle loop and of 1-2 ahead of
CalcGoToTaskType's second Get; 5f5a30's components are numbered in C2's later pass, which brackets don't reach.
