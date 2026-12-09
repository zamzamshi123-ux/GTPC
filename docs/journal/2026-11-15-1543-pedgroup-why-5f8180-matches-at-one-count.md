# 2026-11-15: why 5f8180 matches at one symbol count mod 64, and why nothing widens it (pedgroup)

**Done.** Took `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (5f8180) apart with the logging compiler at
shifts 0, +1, +2, +3, -1 and +56, the pool hook (ida/pool/kit) on all of PedGroup.cpp at 0 and +1, and C2's code in an
IDA copy (`ida/pedgroup/`). The only difference at a bad count is one instruction: the two reloads at the second
loop's exit swap (`mov edi, iNoOfPeds` / `mov ebx, pPedGroup` is the original's). The allocator gives the two
variables' first ranges ids 10/8 at the good count and 8/10 at a bad one, and the ids come from the unused constants'
live ranges, freed in bucket order and reused last-freed first (symptom 2026-11-15-1541). A 64-shift /FI try-func sweep
on main 8de9e9d58 matches the prediction at every shift: shift 0 only.

**Learned.**
- It is ONE tie on ONE symbol: `CTaskComplexSequence`'s constructor (front-end number 42759 on main, bucket 7) must be
  released between the unused constants 6 and 7. Nothing else moves with the count: C2's symbol numbers, pools and
  late temporaries are identical at both counts (the pool hook's sym/free/pool events match line for line), so it is
  neither a pool boundary (#2513) nor an equal-rank hash (#2605), and tvhook has nothing to show.
- The window's width is the distance between the buckets of constants 6 and 7, and the original's code fixes both
  (they are the unrolled first loop's immediates, and -1 is the exception state). So no source that gives 5f8180's
  bytes can widen it. The DWARF's locals for it are exactly ours, and Android's text adds no constant.
- Moving includes moves the bucket without widening it: TaskAttack.h after TaskBasic.h in PedGroup.cpp shifts the
  constructor by -1539 (-3 mod 64), TaskAnims.h by -915 (-19), both by -22. Android's PedGroup.cpp lists TaskAttack.h
  after TaskBasic.h, but its first include, Events.h, pulls TaskAnims.h, TaskAttack.h and (through TaskSeekEntity.h)
  TaskBasic.h, so in Android's translation unit both come first. Neither move is backed.
- PedGroup isn't the only block. Pad.h isn't in PedGroup.cpp's translation unit at all, so Pad.h's body and
  MAX_NUM_BIG_MESSAGES cost PedGroup nothing. Every item #2620 left blocked shifts Init_overlay's 5bd830 by +2 to +6,
  and its current window is -12..-2, 0, +16..+24, so they would stay blocked even if PedGroup took any count. 5bd830
  works the same way: its unused entries are four string literals (113392 and 113663-113665 on main), so its window is
  where the 63 -> 0 wrap falls among them.

**Decided.** No source change. The only levers for PedGroup are a net header change of 0 mod 64 ahead of
TaskBasic.h:691, or moving that declaration's place in the unit, and neither widens anything. So none of the blocked
header items was tried under a wider window.

**Next.** Land header items only in sets that net 0 mod 64 for PedGroup and fit Init_overlay's and Stats' windows
together, for example a block of real DWARF members that adds exactly 64 to every unit. Init_overlay 5bd830's window can
be predicted from its four literals' keys the same way, without a sweep.
