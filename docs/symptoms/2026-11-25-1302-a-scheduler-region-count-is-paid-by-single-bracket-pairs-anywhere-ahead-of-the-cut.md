# A scheduler region count is paid by single bracket pairs anywhere ahead of the cut

Family: floats

**Symptom:** a long branch-free block has the original's instructions, but from some point on the integer ones sit a
place or two off among the x87 ones, and a pile of nested brackets (`(((((((xy + 1.0f))))))) * 0.5f`, FAKEMATCH #2302)
was what matched. That's the 82-node region cut ([the scheduler](../decompiling.md#the-scheduler)): cl 13 makes one `#615`
per bracket pair round float arithmetic, nested pairs included, so the pile is just a count of nodes ahead of the cut.

**Try:** spread the same count over single pairs a person would write, anywhere in the block ahead of the cut. In
CAEVehicleAudioEntity::ProcessAIHeli (4fee20) the original needs 6 or 7 nodes more than libGTASA's one pair: 4 for
`(20.0f * AudioLog10(x)) + c` on the three volume lines and `((fAngle * 0.2f) + 1.0f)`, and 2 for any two of seven more
pairs (a whole right-hand side, the log term's sum) matched, 21 of 21 two-pair and 35 of 35 three-pair placements; 5
more is 7 bytes off, 8 more 5 bytes off, and a pair on the statement the cut falls in (the frequency's whole right-hand
side) counts 0. So "anywhere" means ahead of the cut in the scheduler's stream order: aud59 re-measured the model on its
own and found the pairs plain code
([11-25-1543](2026-11-25-1543-single-bracket-pairs-that-pay-a-scheduler-count-are-plain-code-and-only-nodes-ahead-of-the-cut-in-stream-order-count.md)).
A named float for one use is a node too, but a new local can move the frame (fUpDot here: 611 bytes). Measured with
sch's kit (`~/.cache/gtasa-pc/fm/sch/kit/`: heli.py, grid1.py; the logs replay in
`~/.cache/gtasa-pc/ida/sched/kit/sim.py`, 32 of 32 regions of 4fee20).
