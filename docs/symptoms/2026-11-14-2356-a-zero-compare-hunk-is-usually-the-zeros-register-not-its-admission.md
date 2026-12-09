# A zero-compare hunk is usually the zero's register, not its admission

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** one side compares with a register holding 0 (`cmp eax, edx`, `cmp [esi+18h], ecx`) where the other has
`test eax, eax`, and the zero-compare rule (2026-11-14-2300) suggests holding the value in a named local. In nine drafts
with such hunks (RenderWare 80e270, 7c9680, 761170, 7f5b10, 759790 against their SDK objects; game 4dd4a0, 5d9900
against the exe) the tested operand was a variable on both sides every time: a loop pointer assigned twice, a
parameter, a value used again, or a C2 temporary kept for a later reuse (bameshop's cached `tri1`, which the SDK compares
with its zero, so a reused temporary is admitted like a named variable). What differed was where the zero's range ran:
the original's zero was in a register through the test and ours had ended or lived elsewhere, so the fix is in the
allocation, not a local. A test can also be a loop variable's register: 761170's draft had `cmp eax, ebx` with ebx
holding `n = 0` at the spot loop's entry, where the SDK object has `test ecx, ecx`.

**Try:** before adding a local, check that the tested operand isn't already a variable on our side, and that the
other side's zero is live there (its `xor` and its other uses). In 761170 the hunk was the loop's shape: numRadius
tested and incremented after the if (`test al, 3; jne; ...; inc eax`, not `numRadius++ & 3`), and one uninitialised
`radius` declared for both light loops, which the SDK loads once ahead of the point lights and finds in ebp for the spot
loop (210 -> 197 instructions off the SDK object, 98 -> 85 masked). An `ltm` local before each `_rwD3D9VSGet*InLocalSpace`
call gives the SDK's push order there (the matrix first, then `push esi`), but every added local moves the frame.
