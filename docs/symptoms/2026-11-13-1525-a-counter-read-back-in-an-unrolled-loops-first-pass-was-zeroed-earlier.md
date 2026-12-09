# A counter read back in an unrolled loop's first pass was zeroed earlier

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.

Family: loops

**Symptom:** cl unrolls a small loop with two counters, and in the original the first pass reads one of them back from
the stack (`mov ecx, [esp + 14h]` in one arm, `mov esi, [esp + 18h]` in the other) after both were stored as 0 right
after the last call, where ours folds both zeros into the first pass and keeps them in registers. The frame is also a
few slots bigger in the original.

**Try:** zero the counters before the statement that sits between them and the loop, not just ahead of the loop:
`Int32 Indices[4], OfMin = 0, OfMax = 0;` ahead of the MinY expression (or `OfMin = 0; OfMax = 0;` moved above it)
matched `CWaterLevel::AddWaterLevelQuad` (6e7ef0), frame 0x24 -> 0x2c; Android's order (MinY, then the two zeros) and
`OfMax = 0; OfMin = 0;` above MinY did not.
