# A paren node takes the fadd's latency, so the fcomp issues before the integer stores

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: floats

**Symptom:** integer stores or `xor reg, reg` clears that the source writes before a float comparison sit in the
original between the `fadd` and the `fcomp` (one of them) and after it (the rest), where ours puts them all between.
`CWaterLevel::SetUpWaterFog` (6ea9f0): `posPlayer.z < z + m_fWaterFogHeight` with three flag clears ahead of it.

**Try:** read the `sched` lines. With a plain sum, the `fcomp`'s edge from the `fadd` has the x87 result's latency
(`succ: 7/3`), so the `fcomp` isn't ready for three cycles and every clear fills the gap. A bracketed sum, or a named
float local holding it (the same `paren` in the IL), adds a `#615` node that takes that latency instead (`fadd` `succ:
8/0 7/3`): the `fcomp` is ready one cycle after the `fadd`, and only one clear goes between them. So
`posPlayer.z < (z + m_fWaterFogHeight)` gave the original's order where moving the clears around didn't.
