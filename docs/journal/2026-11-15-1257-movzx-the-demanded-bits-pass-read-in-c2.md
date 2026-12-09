# 2026-11-15: the movzx fold and the imm32 short constant are one demanded-bits pass in C2 (movzx)

**Done:** found, in an IDA copy of cl 13's C2 (ida/movzx, notes there), the stage behind the two closest game drafts'
one-instruction gaps, and checked it with tiny logging compiles and patched-out calls (kit/bis.sh).

- Bisection: patching single calls out of the logging C2 put `movzx` back only when the global optimiser's
  demanded-bits pass (1072C8AB, called from 107355EE) was skipped. Every later pass (colouring, the scratch picker,
  the peepholes) leaves a movzx alone. The same skip turns `mov eax, imm32` back into `mov ax, imm16` for a short.
- The pass walks each block once, in order, to a fixpoint. A widening becomes a copy when its ONE use needs only the
  low 8 or 16 bits (an `and` mask below 0x100 or 0x10000, a byte or word use, a shift count) and that use is in the
  same block or in one already visited. A 16-bit def whose variable only needs 16 bits is widened to 32 bits. Symptoms
  2026-11-15-1257-* have the rules and the tiny cases.
- Constants are substituted into their uses in 10734D48, the optimiser's first stage, whenever one def reaches the use
  (a call between doesn't stop it unless the local escapes). A second reaching def keeps the constant a variable.
- 5d8980 `IsEnvirinmentMappingSupprted`: matches whole with a dead join between the widening and the `& 1` (`bool
  bDebug = false; if (bDebug) r = 0;`). It's invented text and the function is PC only, so it stays a draft with the
  form in its comment.
- 4e7990 `GetMovieMedia`: invalidTrack sharing its return with the two early eax returns (nested `if (err == noErr)`
  blocks) gives the exact invalidTrack path, but the esi save moves to the entry (66 bytes). The rest is f2598's
  shrink-wrapping condition. Comment updated.
- `mcp__ida__decompile` was unreachable (no bridge endpoint), so decompiling went through execute_python on the copy.
