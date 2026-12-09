# 2026-11-17: CustomPipeRenderCB's ebx zero comes from Alloc's pData taking edi

**Done:** 5d9900 `CCustomCarEnvMapPipeline::CustomPipeRenderCB` 93 -> 36 lines off (rank-drafts; 67 -> 3, masked 11 -> 1,
with the `#pragma auto_inline(off)` probe round the four render helpers, which stays out of the source). The inlined
`AllocEnvMapPipeAtomicData` (5d96f0, still matching) now stores New()'s result only into `*ppData` and copies it into
`pData` after the NULL test, as libGTASA's rows have the store and test (1260-1261, inside a block); the early return and
the copy are tagged FAKEMATCH #2981.

**Learned:** #2949's "weight > 0" requirement was a symptom: the zero's piece is cut down to the allocation blocks only
when `pData` holds edi there (the region kills at the edges of the hole it leaves in edi's ranges). `pData` tied eax
(New's result) with edi (sub_5d8590's argument) and took eax. Symptom file
2026-11-17-*-a-dropped-zero-is-cut-where-another-range-holds-a-callee-saved-register.md. cl 13's piece weights are not
VC6's #2960 rule here: the 42-block piece crosses dozens of calls and weighs -4, so calls don't count as reloads.

**Not eligible / no change:** #2833's case return (code follows the switch), #2829's shared return (no early return),
#2896's function scope for the loop's flags, fSpecular/fPower or transScale, a named zero, chained zero stores.

**Next:** the colour's byte copy: the original stores each byte before loading the next (a store -> load dependency the
scheduler sees); no spelling tried gives it. The four helpers' unit stays Almamu's call.
