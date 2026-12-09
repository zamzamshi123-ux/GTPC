# 2026-11-14: idasched, cl 13's scheduler pick rule read from C2 and replayed

**Done:** read cl 13's list scheduler in C2.DLL (from the `sched` hooks of the logging compiler outward: the region
cutter, the dependence graph, the priorities, the ready list and the per-cycle pick with its unit model), wrote a
simulator that replays a `sched` log with that rule, and checked it on tiny functions and on 5629 regions of carctrl,
Automobile, Trailer and Sprite: 5555 come out exactly as logged, and every one of the other 74 involves C2 folding a
pointer step into a later memory operand, which the log doesn't mark. Applied it to the Set4Vertices2D pair and to
CTrailer::SetupSuspensionLines and left notes in their drafts.

**Learned:** the rule is in [the symptom file](../symptoms/2026-11-14-2251-cl13s-scheduler-rule-one-integer-and-one-x87-node-a-cycle-ties-to-block-order.md).
In short: priorities are fixed before issuing; the ready list is priority first, block order second, nothing else; each
cycle takes at most one integer-or-pseudo node and one x87 node, walking the list from the top again after every pick,
and they come out in priority order; costly instructions (`fdiv`, `imul`, `movzx`) hold their unit for a few cycles.
A `#615` bracket node is on the INTEGER unit. None of the three drafts is a tie: 70e1c0 and 70e2d0 need other
dependence edges in the original (four priority nudges reproduce 70e1c0's whole region, so the graph itself differs),
and 6cf1a0's store crosses a jump, which no region does.

**Decided:** 430050, 436540 and 72cae0 were claimed in the six hours before this run, so they were left alone.

**Next:** the simulator can answer "what node count or priority would give the original's order" without compiling:
use it (kit in `~/.cache/gtasa-pc/ida/sched/kit/`) on the drafts whose remaining difference is an order inside one
block, then look for the source form that gives that count or edge. The log could also mark folded pointer steps.
