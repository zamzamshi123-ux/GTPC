# VC6: two callers that share a start and expand fewer calls than ours have it as a function of their own

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.

Family: calls

**Symptom:** under RenderWare's VC6 two functions that begin with the same run of statements each expand a few more of
their later calls than the original does, and no size of the callee fits both. Seen in d3d9rendst.c:
`_rwD3D9RenderStateOpen` (7fcac0) expanded `RwD3D9SetRenderState` at its first 18 calls and `RwD3D9SetSamplerState` at
8 where the original has 16 and 1, and `_rwD3D9RenderStateReset` (7fd100) at 23 and 6 where the original has 19 and 0.

**Seen**, with the logging VC6 (`tools/logging-cl.py`, `inline`/`caller`/`call` lines):

- Open is 982, so its budget is 1964, and Reset 1087 and 2174. `RwD3D9SetRenderState` is 76 and
  `RwD3D9SetSamplerState` 71. For the original's counts the budget has to be 1287 to 1291 in Open (sixteen at 76, one
  at 71, and under 71 left) and 1444 to 1514 in Reset (nineteen at 76 and under 71 left): 673 to 677 less in Open
  and 660 to 730 less in Reset.
- A statement moved out of a caller into a callee that's expanded takes its size off the caller, so twice that off the
  budget, and is charged once more as part of the callee: three times its size, less the call. The two functions' common
  start (three memsets, three loops and the material cache's stores) is 237 as a function; without it Open is 760 and
  Reset 865, which leaves 1283 and 1493 once it's charged.
- With it as `static __inline void inlined_7fcac0(void)`, called first in both, Reset expanded the original's nineteen
  and Open sixteen with 67 left, 4 short of the sampler call; `if (stage != 0)` for `if (stage)` in the stage loop is
  2 more units, so 4 more of budget, and Open expanded the sampler call too. Both then matched once the rest was
  right (below), from 421 and 529 instructions off.
- As plain `static` the function wasn't expanded at all: a function of 175 or more is only offered if it's `__inline`
  or a static with one caller (2026-11-13-0717-vc6-offers-a-function-of-175-*).
- What was left once the calls were right: `stage` is `RwInt32` (the loop's `jl`, and its pointer into the stage
  cache); the material cache's stores are in the order the scheduler shows with `memset(&LastMaterial, ...)` first;
  `_RwD3D9StateCache.stage[stage].maxAnisotropy = 1` comes before its `RwD3D9SetSamplerState` call.

**Try:** take the budgets the original's counts need (16 x 76 + 71 here) from the log's, divide the difference by
three, and look for statements of that size that both callers share. The name of such a function is a placeholder, and
its extent and `__inline` are inferred, so tag it (FAKEMATCH #2167 here).
