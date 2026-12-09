# A slot passed twice to one call can be two locals, one never set

Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.

Family: locals

**Symptom:** a call passes the same stack slot by reference twice (`lea ecx, [esp + 34h]` for two of its arguments),
the code is the original's, but the frame comes out in another order, and the frame model gives the original's order
with that variable one reference short.

**Try:** pass an unused local for the argument the callee doesn't read. A local that is never loaded or stored directly
is live with nothing, so it shares the first slot it fits, and the variable keeps the references it really has. In
`CWaterLevel::RenderBoatWakes` (6ed9a0) `RenderWakeSegment`'s width argument, which it ignores, is the DWARF's
`fTimeWidthMult` (declared, never set): it packs into `fWaveZ`'s slot, `fWaveZ` has two references instead of three
and goes after `LoopBoats`, and every stack offset of the function matches. Passing `fWaveZ` twice can't give that
order, as no block order puts the call after the loops' latches
([2026-11-15-0209](2026-11-15-0209-order-regs-is-reverse-postorder-with-the-jump-target-visited-first.md)).
