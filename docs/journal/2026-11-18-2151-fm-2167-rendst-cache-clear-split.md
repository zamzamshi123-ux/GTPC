# 2026-11-18: #2167, the cache-clearing helper of _rwD3D9RenderStateOpen/Reset (notes only)

**Done.** Looked for a natural form of `inlined_7fcac0` and of the two `if (stage != 0)` in d3d9rendst.c. The tag stays as it was.
Tried 14 variants with `try-func.py` (7fcac0 Open, 7fd100 Reset) and the VC6 logging compiler (`logging-cl.py --vc6`).

**No name to use.** rwcore.lib's d3d9rendst.obj has no symbol for the helper. Its symbol table has the globals, the
exported functions and `_rwD3D9RenderStateFlushCache` but no static function, so the SDK expanded it everywhere too.
The only other `ClearCache` names in the lib are `D3D9ClearCacheMatrix` and `D3D9ClearCacheShaders`, from other objects.
The SDK has no `.c` sources under `deps/` and its headers don't declare a helper. The Android build has no D3D9 driver:
its RenderWare is RWMBR's OpenGL one, with `EmuRenderState.cpp` and no counterpart file. So any split into functions needs
names that aren't in the SDK.

**Learned (sizes, from the logging compiler).** The parts of the shared start, written as functions of their own:
render-state cache 97, texture-stage cache 97, sampler memset 21 (40 or less, so it's free), material cache 55. Each
part's body is 11 less than that. Open is 756 plus 4 for each call statement, plus 2 with `!= 0`. The original's
expansions need Open's budget after the helpers to be 1287 to 1291, and Reset's 1444 to 1514 (Reset is always Open's plus
210 here). Written as a condition: `charges - 8 * calls - 4 * (!= 0)` must be 221 to 225.

| Variant | Open | Reset | Open's budget left |
|---|---|---|---|
| Shared start in each body, in a `{ }` block | differs (0x825 bytes against 0x710) | differs | far over |
| Same, with the locals shared at the top | differs (0x82e bytes) | differs | far over |
| One `static`, no `__inline` (both ways for `stage`) | not expanded, a call | differs | – |
| One `static __inline`, `if (stage)` | differs | matches | 1283 |
| **One `static __inline`, `if (stage != 0)` (the source now)** | **matches** | **matches** | **1287** |
| Two statics: render state / the rest (both ways for `stage`) | differs | matches | 1280 (plain) |
| Three: render / texture+sampler / material (both ways) | differs | matches | 1277 (plain) |
| Four: render / texture / sampler / material, `if (stage)` | differs | matches | 1295 |
| Four, `!= 0` | differs | matches | 1299 |
| Four, plain, `sizeof(LastMaterial)` for `sizeof(D3DMATERIAL9)` | differs | matches | 1295 (sizeof costs the same) |

By the formula, every two-function split gives 232 (228 with `!= 0`) and every three-function split 214 to 235. Four
functions give 217, and five give less. Making one helper call the others is worse (241), as their charges still come off
Open's budget. Only the single function with `!= 0` lands in 221 to 225. The four-way split, the one a per-cache layout would suggest,
is 4 to 8 short. It would need 4 to 8 more charged nodes in some helper, or 2 to 4 fewer in Open, from code that
compiles the same. Nothing tried does that.

**Decided.** Keep the source and the tag as they are. No natural form without a name exists, and the forms with names
all use made-up names. Of those, only the current one matches.

**Next.** The issue's "what would settle it" still holds: RenderWare's own d3d9rendst.c. If someone gets it, the
four-way split is the first thing to check against it.
