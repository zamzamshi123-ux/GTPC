# 2026-11-14: solo91, RenderWare's last 44 functions

**Done**
- Listed RenderWare's 44 unmatched functions: 35 drafts and the 9 hand-written routines of `_rwcseg` (857000-857432,
  `asm/rwcseg/`: the `rwIntelx86Asm*` transforms, `rwProcessorInitialize`/`ForceSinglePrecision` and two helpers, with
  `push eax` prologues and `fnstcw`/`fldcw` on `_rwdseg` data). None is in config/rewritten.csv. The seven drafts zsrv's
  idavc6r had claimed (75e5e0, 81edc0, 7578c0, 8001e0, 75eed0, 7f8640, 81ea70) were left alone.
- Matched `_rwFreeListAllocReal` (801c30, #366): `heap[i] |= mask;` and `if (freeEntry) break;` after the full-byte
  if/else (docs/symptoms/2026-11-14-2244-*).
- Swept single-statement forms over the other free drafts with a scratch mutator scored by `tools/rank-drafts.py`
  (compound assignments and back, operands of compares and commutative ops turned round, `!x` and `x == NULL`, `++`
  forms, if/else inverted, adjacent statements swapped, a trailing `break`/`return` test moved after its if/else). No
  other match. Partial gains, none kept, as the forms aren't evidently the original's: RxLockedPipeUnlock 79 -> 76 with
  the outputs loop's `numOutputs == 0` arm first (its note already said the NULL arm comes first in the original),
  ImageFindFormat 77 -> 76 with the palette arm first, Blend1Weight 33 -> 31 and Blend2Weights 90 -> 88 with a point and
  a normal blend swapped (not the original's order), DynamicVertexBufferLock 46 -> 41 with the size store ahead of the
  inlined Destroy (the original stores it after).
- DynamicVertexBufferLock (7f5b10): with `vertexSize` declared `volatile` as a probe, CurrentDynamicVertexBufferManager
  becomes one web in ebp, as in the original (46 -> 32). So the gap is vertexSize's priority (57 against the global's
  45): the original leaves vertexSize in memory and reloads it per block. No natural form found that does it.

**Next**
- The `_rwcseg` routines are assembly in the original; they can only count if the build gets a way to take an `.asm`
  source (a tools question for the maintainer).
- The sweep stopped before 80f0d0, 7c9680, 80e270, 81e720, 754e20, 80af60 and 7c90d0.
