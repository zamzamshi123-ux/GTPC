# 2026-11-17: d99, CustomPipeRenderCB (5d9900) matches

**Done:** `CCustomCarEnvMapPipeline::CustomPipeRenderCB` (5d9900) is accepted, with FAKEMATCH #3021 (two probes for
one fact). The draft was 36 lines off (33 with registers and stack masked).

**Learned:** the masked read showed no misplaced statement: 30 of the 33 were the inlined `D3D9RenderNotLit` and
`sub_5daac0` (the original calls 5da640 and 5daac0), and the last 3 the colour's byte copy order. w16a's
`#pragma auto_inline(off)` round the four render helpers fixes the first (36 -> 3). The copy order has the same cause.
cl 13 has compiled `sub_5da790` in this unit, knows `&color` doesn't escape, and lets each byte load pass the store
before it. A small test shows this: with an extern callee each store has a `sched` edge to the next load, and with a
callee defined in the file there's none. A dead `if (0)` call passing `&color` to a declared function (#2712's escape)
gives the original's copy with no code. Together with the helpers' placement after `CustomPipeAtomicSetup`, both
point to the helpers being in another source file. Which one is the maintainer's call, so they stay here.

**Next:** if the helpers' file is found, move them there and drop both probes (#3021).
