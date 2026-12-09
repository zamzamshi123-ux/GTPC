# Unused constants hand their live-range ids to the next ranges, in reverse bucket order

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** a function matches at one symbol count out of 64 and no other, and what flips is a tie between two ranges
of the register allocator (two reloads, two stack slots) that nothing in the function seems to decide. A /FI sweep
gives a window one value wide: `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (5f8180) matches at shift 0
only, and at every other shift its two reloads at the second loop's exit come out `mov ebx, pPedGroup` before
`mov edi, iNoOfPeds`.

**What it is** (cl 13.00.9466's C2.DLL; names from the study's IDA copy): before register allocation every constant
and global address a function uses gets a temporary in a 64-bucket table, keyed by the constant's value or the
symbol's front-end number (1071d787, newest first in each bucket), and each temporary gets a live range with an id from
the allocator's counter. The temporaries no code uses are then let go bucket by bucket, 0 to 63, newest first
(10721e55). Letting one go pushes its live-range record on a free list and the record KEEPS ITS ID (10718d52). The
ranges the allocator makes after that (a spilled variable's range, the x87 ranges) pop that list first (107180f0), so
they take the released ids in reverse release order. Ids break ties later: of two split variables the higher id is
reloaded first. That is the whole link between a header's symbol count and the code: C2's own symbol numbers, pools
and late temporaries don't change with the count (the pool hook logs the same events for all of PedGroup.cpp at two
counts), so it's never a pool boundary or an equal-rank hash.

For 5f8180 the unused temporaries are the constants 5, 6 and 7 (ids 6, 7, 8; the unrolled first loop stores them as
immediates), -1 (id 26, the exception-state store) and `CTaskComplexSequence`'s constructor (id 10), whose address goes
to `__vector_constructor`. The next ranges are `pPed`, `pPedGroup` and `iNoOfPeds`, in that order. The original's
reload order needs `iNoOfPeds`'s id to be above `pPedGroup`'s, so the record let go third from last must have a higher
id than the one let go second from last. Only the constructor (the highest id) can give that, and only when it goes
between 6 and 7, which means bucket 7 exactly. Bucket 6 gives ids 8/7, buckets 8-62 give 10/8 and bucket 63 gives 26/8,
all the wrong way round. That's one tie on one symbol, predicted for all 64 shifts and confirmed by a 64-shift /FI
try-func sweep. A tiny case (constants 5 and 9 plus one global's address moved through buckets 3, 5, 7, 9 and 13 by
/FI pads) gave the predicted parameter ids at all five.

**Why the window can't be widened:** its width is the distance between the buckets of the two constants the
constructor must fall between (6 and 7). Those constants, the -1, their ids and the ranges that take them are all fixed
by the function's code, so any source that compiles to the original's bytes has the same one-bucket window. The
original's own constructor number was 7 mod 64 as well. Neither the DWARF (its locals are exactly ours) nor Android's
text adds or removes an unused constant. Only the constructor's number can change, and that is the count of symbols
declared before `TaskBasic.h`'s `CTaskComplexSequence();` in PedGroup.cpp's translation unit.

**Try:** compare the logging compiler's `constant` lines (refs=0) at a good and a bad count, then the colour log's
`dropped`/`node` ids of the ranges that differ. List the unused entries in bucket order with their ids, and work out
which ranges pop them. The window is the run of buckets where the moving symbol keeps the decisive pair's ids in the
right order. A header change can only be absorbed by moving the critical declaration (here, the headers included
ahead of TaskBasic.h): moving TaskAttack.h after it in PedGroup.cpp shifts the constructor by -1539 (-3 mod 64),
TaskAnims.h by -915 (-19), both -22. Android's own PedGroup.cpp reaches both before TaskBasic.h through Events.h, so
neither move is backed.
