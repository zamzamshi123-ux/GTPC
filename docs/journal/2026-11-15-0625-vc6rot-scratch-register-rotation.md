# 2026-11-15: VC6's eax/ecx/edx rotation read from C2 (vc6rot)

**Done:** found the routine behind the "one turn off" in VC6's scratch registers that several RenderWare drafts note,
in a copy of the VC6 C2.DLL (build 9044), and checked it with a hook that logs each pick. The rule is in symptom
2026-11-15-0625. Notes only: no function matches.

- After colouring, one walk over the function's instructions (C2 1070a291) gives a register to each temporary still
  without one, as it is defined, after the registers dying in that instruction are freed. The picker (1070c32b) tries
  the preferred register first: a copy's source register, or the base of an `lea [reg]`. Next it goes round-robin over
  eax, ecx and edx from one pointer that lives for the whole function. Last come the first free register and a spill.
  Only the round-robin moves the pointer. It starts at eax at each function and is never reset at blocks or calls.
- Experiments: six tiny files (`ida/vc6rot/kit/t/`), with a logging hook (`kit/rothook.py`, which patches only the
  worktree's `build/logging-cl/VC6/C2.DLL` and restores it). Every pick's register was the predicted one. A `?:` turned
  into neg/sbb takes one ordinary turn. Tails that are written out in both arms and then cross-jumped keep a turn per
  arm.
- 816a80 `_rpMatFXD3D9VertexShaderAtomicDualRender`: 62 picks. Its 6 instructions off are exactly picks 5-7, one turn
  late. Pick 8 resynchronises because eax is busy. The SDK object needs one more round-robin pick of eax between the
  dispatch argument's load and the matrix load, or eax kept busy there. The uvAnim test after the if/else gives the same
  picks. I didn't find the source form that does it.
- 749f70 and 7ffff0 aren't rotation: each is one load scheduled one slot away, with the SDK's register (AA3's
  insertion order).
- Not reached: the other drafts whose comments say "one turn" (skind3d9.c's loops, d3d9convrt.c:357, babinwor.c:473).
  With the hook, their pick streams can be checked against their SDK objects the same way.
