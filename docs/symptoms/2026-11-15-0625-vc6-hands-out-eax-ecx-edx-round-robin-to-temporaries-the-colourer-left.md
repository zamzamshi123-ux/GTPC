# VC6 hands out eax, ecx and edx round-robin to the temporaries the colourer left

Folded into docs/decompiling.md#scratch-registers on 2026-11-15.

Family: locals

**Symptom:** a RenderWare draft (VC6) has the original's instructions, but from one point on its short-lived loads take
eax, ecx and edx one step off the original's (ours eax where the original has ecx, then ecx for edx, edx for eax), and
the colour log has no range for those loads. The rotation can snap back into step a few loads later.

**Try:** count turns, not ranges. After colouring, VC6 walks the function's instructions in their order at that point
(blocks as laid out, the instructions inside a block in IL order, so a call's arguments from the last to the first) and
gives each temporary still without a register one, as it is defined, after freeing the registers whose values die in
that instruction. It keeps one pointer for the whole function, which starts at eax. In order, it tries:

1. The temporary's preferred register, if that register is free. A copy (`mov`) prefers its source's register, and an
   `lea` of a bare base register (no index, no displacement) prefers that base. This doesn't move the pointer.
2. Round-robin over eax, ecx and edx from the pointer, skipping any register that holds a live value or is written
   while the temporary is live. The pointer then goes to the register after the one taken, wrapping from edx back to
   eax. This is the only thing that moves the pointer.
3. If all three are taken: the first free register in the order eax, ecx, edx, esi, edi, ebx, ebp, and then a register
   to spill. Neither moves the pointer.

The pointer is reset only at the start of each function (and at one pseudo-op under /ZI). It isn't reset at labels,
calls or blocks. So every round-robin pick before a load counts, whatever the block, and each copy of code written out
in both arms takes its own turns even if the jump optimiser later merges the tails. A register freed by the
instruction itself (`mov eax, [eax]`) is free again, but the round-robin doesn't prefer it.

A temporary given a register through step 2 whose instruction is gone from the output is a turn with no instruction.
That can only come from the passes that run after the assignment: the jump optimiser (cross-jumping, threading) and the
scheduler's peepholes. To shift a run of loads by one turn, the source has to put one more round-robin pick before the
first of them, or keep the register it would take busy there. One more coloured range doesn't do it, and neither does
a copy whose source register dies there, as that copy takes its preference.

Checked on six tiny files (a call's arguments through pointer chains, an argument held in a callee-saved register, a
`?:` turned into neg/sbb, which takes one ordinary turn, a test of a pointer, cross-jumped tails, and pressure enough to
keep values in memory). A hook that logs each pick (`rot line=... reg=... busy=... ptr=...`) gave the predicted
register for every pick, and in `_rpMatFXD3D9VertexShaderAtomicDualRender` (816a80) it gave 62 picks. There, the 6
instructions off are picks 5, 6 and 7 (the UV matrix, desc and the base raster), which take eax, ecx and edx where the
SDK object has ecx, edx and eax. Pick 8 is the same in both, since eax is busy there. That fits the SDK object only if
there's one more round-robin pick of eax between the dispatch argument's load and the matrix load (in IL order, after
`mov edx, dispatch`), or if eax isn't freed by the matrix load. Neither can come from the colourer. 749f70
(`_RpClumpClone`) and 7ffff0 (`_rwD3D9ImageFindFormat`) aren't this: each is 2 instructions off from one load
scheduled one slot away, with the same register as the SDK object's.
Read in C2 (VC6 build 9044): the picker at 1070c32b, its pointer at 107b1418, set to the list 107c49d4 (eax ecx edx esi
edi ebx ebp) by the walk at 1070a291 (uses 1070a404, then defs 1070a4ab).
