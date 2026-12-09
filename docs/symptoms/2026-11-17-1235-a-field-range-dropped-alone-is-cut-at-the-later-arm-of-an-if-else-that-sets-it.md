# A field range dropped alone is cut at the end of the later-numbered arm of an if/else that sets it

Family: locals

**Symptom:** after `if (c) v = a; else v = f(...); w = v;`, two of v's field ranges are coloured across both arms and
the copy, but the third gets a kill right after its def in one arm. Its piece reaching the copy then weighs 0, so it
takes a scratch register (6513a0, CTaskUtilityLineUpPedWithCar::ProcessPed: vecOffset.z). The kill's line in the log
(214) belongs to no statement nearby.

**What cl 13 does:** when a pick empties neighbours' free sets, colour_after_pick_drop_neighbours (107289af) passes
the dropped set to colour_insert_region_kills (1074ea54). With 3 or more ranges (and the function's count gate,
1086f3c4 >= 100) blocks are grouped by predecessors and successors and kills go on group boundaries (1074ef67 etc.).
With fewer ranges, each range goes through sub_1074F745, whose kills come from sub_107271B3 (a single-range kind-28
tuple; al = range, edi = the tuple it follows), not colour_insert_kill_tuple (1074f0c6). The walk takes the range's
blocks in block order. Each unvisited block starts a region and floods FORWARD only, into successors where the range
is live in. A block whose successor already has an earlier region gets a kill at its end (anchor = the tuple before
the block's end, return 1074fc36), so in an if/else that defines the field in both arms, the later arm is cut. The
tuple takes C2's current-line global, which is stale, so its line means nothing. sub_1074F4A1 also puts kills inside
blocks where the range runs out of registers (1074fafc).

In 6513a0, x and y are dropped five at once (group path, no kill). z is dropped alone, one pick later, because it
doesn't interfere with the bike block's GetPosition() pointer (z is set again in that arm), which took edi from x and
y. Probe check: an integer read of z after that pointer's use puts z in the same drop, and all three pieces get the
original's registers.

**Try:** when one of several similar ranges is cut where the others aren't, read the `dropped` lines: a range dropped
alone (or with fewer than 3) takes the per-range walk. Find the pick that empties each one and make them empty in the
same pick, usually through which neighbour takes their last register first. Hook 107271b3 to see the per-range kills
(helpers/s1e/killhook3.py; nbrhook.py logs each pick's neighbour set).
