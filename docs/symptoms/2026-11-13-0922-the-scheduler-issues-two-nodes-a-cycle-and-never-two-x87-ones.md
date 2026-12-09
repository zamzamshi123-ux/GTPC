# The scheduler issues at most two nodes a cycle, never two x87 ones, and a pseudo-instruction takes one of the two

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** one integer instruction lands on the other side of an x87 one (`push ecx; faddp` for `faddp; push ecx`) in a
block well under the 82-node region size, with everything else the original's.

**Try:** count slots in the `sched cycle` lines. In hud.cpp's whole log no cycle issues three nodes (4075 issue none,
5965 one, 1086 two), though the region line says `width=3`. The pairs are a `#615` pseudo-instruction with an x87
instruction (468 and 27), an x87 one with an integer one (309 and 54), a call with an x87 one (145 and 77) and two
integer ones 4 times; never two x87 instructions. So a bracket's pseudo-instruction that's ready in the same cycle as
an x87 instruction and an integer one pushes the integer one to the next cycle, without any region edge moving.

`CHud::DrawHelpText` (58b6e0), the GREEN arm's last arguments: `fmul 28.0` and `push eax` (ready 6 cycles after
`__ftol2`) both issue in cycle 106, `mov eax, fTextWidth` in 107 and `push ecx` in 108, before the `faddp` that's ready
in 109. The original has the faddp first, which needs `push eax` in 107: one more node ready in 106, and the only
instruction issued in 105 is the `fld` of the shared `screenHeight / 448.0f`, so a pseudo-instruction right after that
load. **Unconfirmed**, as no source form gave that node: a second pair of brackets round the scale and a `(float)` cast
leave none after the load, and the sum's terms the other way round changes nothing. SCREEN_SCALE_X/SCREEN_SCALE_Y as inline functions, or
with the scale through an inline function, fold constants the original keeps apart and break matched functions of the file (8 of them as functions, 15 more
`DIFFERS` lines with the scale function), so the macros' shape stands.
