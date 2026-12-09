# A bracket between a product and its negation holds the x87 chain back in the scheduler

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** a block that isn't long enough for a region break (71 nodes) has an integer chain woven into the x87 code
a few instructions early: `imul edx`; `mov eax, edx`; `fchs`; `shr eax, 1fh`; `fstp` where the original has `imul edx`;
`fchs`; `fstp`; `fld`; `fadd`; `fstp`; `mov eax, edx`. `CShadows::StoreShadowForPole` (70c750), 45 bytes, with
`DisplacementX = -((Length * 0.5f) * sun.x);` (and Android's `-(Length * 0.5f * sun.x)` 125 bytes).

**Try:** read the `sched cycle` lines for the x87 instruction that's late. A bracket pseudo-instruction (`#615`,
2026-11-13-0353) is a node in its chain like any other, and here the one between each `fmul` and its `fchs` sat ready
for six cycles before it was issued (`22/56320@29` from cycle 28 to 35), which let the division's `mov eax, edx` (ready
at 37) in ahead of the `fchs`. So the bracket to look for is the one whose value is used by the instruction that's
late. `-(Length * 0.5f) * sun.x` has the same instructions (cl still multiplies and then negates, sharing
`Length * 0.5f` between x and y) with no node between the product and the `fchs`, and matched; `(Length * 0.5f) *
-sun.x` and `-sun.x * (Length * 0.5f)` match as well. A bracket moved, not removed: the half length keeps its own.
