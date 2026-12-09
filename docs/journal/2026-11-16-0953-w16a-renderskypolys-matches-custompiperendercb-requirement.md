# 2026-11-16: RenderSkyPolys matches; CustomPipeRenderCB down to one register pick (w16a)

**Done** (#226, #225):

- `CClouds::RenderSkyPolys` (714650) matches, from 170 lines off. clouds.cpp is unchanged: the fix is
  `CMaths::MultNorm`'s body written `{ return (a * b); }`, tagged FAKEMATCH #2818. The function's six grey-colour
  `MultNorm` calls each gain one scheduler node, ahead of the first region cut. That takes the cut, and every later one,
  to the original's place, so no per-cut sweep (#2778) was needed. A full build matches with the header change. The
  draft comment above the function in clouds.cpp is now stale. It was left alone: clouds.cpp was held for #2815.
- `CCustomCarEnvMapPipeline::CustomPipeRenderCB` (5d9900) is still a draft, now 93 lines off (was 128):
  - the material colour is copied member by member (the original's four byte moves);
  - the shininess's `254.0f` is a literal where the const global was. Its pool entry is 86be90, and the order becomes
    fild, `* 1/255`, `* fLightingMult`, `* 254`.

**Learned:**
- The new symptom file: a bracket in a header inline's return adds a node at each inlined call.
- Brackets round class-typed (CVector) subexpressions add no scheduler node, and `* 1.0f` on a scalar line is folded
  away. So asm18's line-by-line bracket search (#2801) has nothing to work on in 714650's vector arguments. Its float
  lines are the six `MultNorm` products in the grey colour.
- 5d9900's helpers: per functions.csv, 5da640, 5da6a0, 5da790 and 5daac0 belong to CustomCarEnvMapPipeline.cpp. But
  they sit after the file's last function (5da610), and before PC_GrassRenderer.cpp (5daae0). The building pipelines
  call two of them, and cl 13 emits callees ahead of their callers. So they're another unit, linked between the two,
  and its name isn't known (11-12-1810). The build places each function by address, so only the inlining differs:
  - no form in one unit keeps them out of line, short of `#pragma auto_inline(off)`;
  - cl 13.00 has no `__declspec(noinline)`.
- With that pragma as a probe, the function is 67 lines off (43 with the stack masked). The frame log shows the frame
  follows from one register pick. The original keeps bSpecMap in memory. Listed ahead of bEnvMap1, it takes `type`'s
  dead slot. bEnvMap1 then takes `repEntry`'s and bEnvMap2 a new byte. ebx goes to the bEnvMap2 block's zero constant
  instead (`xor ebx, ebx; cmp edi, ebx`, live across `New`).

**Decided:** 714650 is accepted with the header bracket tagged. It's one invented part, where the call-site form needs
six. 5d9900 stays a draft and keeps no pragma: the probe is a locator only, and its own file is the maintainer's
functions.csv row move.

**Next:**
- 5d9900: make the bEnvMap2 block's zero outrank bSpecMap for ebx. Four Alloc forms and the Alloc call's position were
  tried, with no change. Then the tail's PreLit/NotLit arm layout.
- Untag #2818 if a backed source of the six nodes turns up.
