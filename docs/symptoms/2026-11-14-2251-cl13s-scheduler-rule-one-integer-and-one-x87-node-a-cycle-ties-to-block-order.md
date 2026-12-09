# cl 13's scheduler, exactly: one integer and one x87 node a cycle, priority first, ties to block order

Folded into docs/decompiling.md#the-scheduler on 2026-11-15.

Family: order

**Symptom:** two instructions come out the other way round from the original, and the `sched` log seems to show a
tie, or a store looks "one slot late" for no reason in the log.

**Try:** read the pick rule below off the `sched cycle` lines before changing source. It was read from C2.DLL (cl
13.00.9466, `/G6` model, which is what the game uses) and replayed by a simulator on 5629 regions of four game units
(carctrl, Automobile, Trailer, Sprite): 5555 come out exactly as logged, and the other 74 all involve C2 folding a
pointer step (`add r, imm`, `lea`, `add r, r`) into a later memory operand, which the log doesn't mark.

- **Regions.** A block is scheduled from its start in regions of up to 81 instructions after a start node (82 nodes).
  A conditional or unconditional jump (and the fall-through marker `#705`) ends a region and is in it; a label starts
  the next one. A call doesn't end a region: it's a barrier inside it (every earlier node goes before it, every later
  one after it). Every IL instruction counts, pseudo-instructions (`#615`) included.
- **Priority** is fixed before issuing and never changes for these settings: `height*1024 + succs*1024`, `+32768` if
  the instruction reads memory, `+8388608` for the compare a branch at the region's end tests, and `+1` for an x87
  instruction that writes memory. `height` is 1 more than the longest latency path to the region's end; `succs` counts
  every dependence edge out of the node, including output edges to EVERY later write of the same register and memory
  edges to every later access that may alias. (Edges that C2 adds while marking foldable pointer steps come after the
  priorities, so a few `prio` values are below what the printed height and succs give.)
- **Ready list:** sorted by priority, highest first; equal priorities go to the node first in the block (`n`, the
  place in the instruction order the code generator emitted). Nothing else: no register pressure, no last-issued unit,
  no source line.
- **Each cycle** the list is walked from the top and the first node that may issue is taken; then the walk starts
  again from the top, so a node made ready by that pick with latency 0 (a load after a store that may alias it, the
  store after a load from the same place) can be taken in the same cycle. At most one node per unit per cycle: unit 0
  is every integer instruction AND every pseudo-instruction (`#615`), unit 2 every x87 one. `imul`/`mul` only need every
  unit to be free and then count as unit 0. So a cycle issues one integer-or-pseudo node and one x87 node at most, and
  they come out in priority order even though they're on different units: `xor edx, edx` (130048) before `fst` (128001)
  in the same cycle.
- **Unit counts:** each issued instruction adds its cost to its unit (1 for most, `movzx`/`movsx` 3, `fild` 1, `fist` 6,
  `imul` 10, `fdiv` 39, `fsqrt` 70, `fsin`/`fcos` 70, `fyl2x` 65) and every unit drops by 1 a cycle; a unit at 3 or more
  takes nothing. While a unit's count is 1 or 2, a node can be taken up to that many cycles before it's ready, and its
  successors then become ready that much later. So an `fdiv` holds every x87 instruction back about 37 cycles, and an
  `imul` holds every integer one back about 8.
- **Latencies** (the `succ: n/lat` pairs): a register result takes the producer's latency (`mov`, `lea`, `add` 1;
  `fld` 1; `fadd`/`fmul` 3; `fild`, `movzx` 3; `imul` 10; `fdiv` 39), +1 or +2 for some memory destinations, +6 when an
  8- or 16-bit register write is read as the whole register (the 7 of `mov dh` -> `shl edx`). An edge out of a `#615`
  has latency 0; memory, anti and output edges have 0.

Checked on tiny functions with the logging compiler (kit: `~/.cache/gtasa-pc/ida/sched/kit/`, `sim.py` replays a log), predicted against logged
issue order: three constant stores with equal priority issue in block order, one a cycle; `q[0] = ga * gb; p[0] = gi;`
issues `fstp` then the load of `gi` in the same cycle though the load's priority is higher (it's only ready once the
store is taken); `q[0] = ga / gb; q[1] = gc;` holds the `fstp` until cycle 38 (ready at 40, x87 count 2); an `imul`
keeps an independent `mov eax, q` back from cycle 2 to 9. Taking out any one part of the rule breaks hundreds of the
5629 regions: ties to the later node 1319, no units 1344, no restart after a pick 340, no count limit 156, no early
issue 302.

So when a pair is the other way round from the original: if both are in the same cycle, their priorities decide; if
not, it's readiness (latency, or one integer instruction per cycle ahead of it). A `#615` from a bracket takes the
INTEGER slot of its cycle, which is why it delays integer instructions and, through them, the x87 instructions
waiting on them. A true tie between two different nodes never decides an order the source can't reach: only the block
order (statement order) breaks it.

Applied: `CSprite::Set4Vertices2D` 70e1c0 and 70e2d0 aren't ties. At 70e1c0's first difference the `fst [eax+12]`
(n15) and `xor edx, edx` (n19) issue in one cycle and the original's order needs n15's height plus succs to be at least
n19's (2 more than now); no region cut (any end from node 51 to 81) and no one extra node in a natural place gives
that, while four priority changes (n15 +2, n41 -12, n39 +6, n60 -3, times 1024) reproduce the whole region, so the
original's dependence graph had other edges. `CTrailer::SetupSuspensionLines` 6cf1a0 isn't the scheduler's: its store
is in another block in the original, and a jump closes its region.
