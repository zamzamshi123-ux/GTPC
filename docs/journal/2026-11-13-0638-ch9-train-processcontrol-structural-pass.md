# 2026-11-13: CTrain::ProcessControl, a structural pass over the draft (ch9)

**Done.** `CTrain::ProcessControl` (6f86a0, 5904 bytes, #284) stays a draft, with five statements changed to what the
original's code reads (the node tests' arm order, the front loop's `||` order, the wheel height's negation, the
static-frame limits' arm order, `MAX(0.01f, step)`): an aligned diff of 87 lines is 23, with the original's instruction
count and one byte more.

**Learned.** docs/symptoms/2026-11-13-0638-*. What's left is in the draft's comment: an `xor edx, edx` ahead of the rear
loop's first load of CurrentNode that the original doesn't have, the rear point's sums' term order, one load's place,
and two x terms. Probes of valued locals move the sums but no count from 1 to 33 gives them all.

**Next.** The rear loop's entry: the original has a plain 16-bit load into the register that then holds NextNode
(`mov dx / movzx ecx, dx / ... / inc edx`), and the loop body's copy has the `xor`, so the two aren't the same text.
