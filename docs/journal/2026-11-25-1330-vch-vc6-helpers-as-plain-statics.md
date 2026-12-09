# 2026-11-25: VC6's inliner offers, and the RenderWare helpers as plain statics (vch)

**Done.** Measured which same-file functions VC6 offers its inliner (docs/symptoms/2026-11-25-1300), then used it on
the invented RenderWare helpers. All with the same bytes (whole-file try-func 0 failed, the full gates green):
- #2547: d3d9convrt.c's `sub_7ffff0_inline` and d3d9dxttex.c's `sub_81e720_inline`/`sub_81e720_inline2` are each
  referred to once, so VC6 offers them as plain statics, whatever their size, and expands them as before. They're now
  `D3D9ImageFindPaletteFormat`, `GetColorBlockColorsDXT1` and `DecodeColorBlockDXT1`, named under the naming rule.
  The bytes show each was a function: the palette helper's locals stay variables in a frame of their own, the colour
  helper's call refers to col_3 before col_2, and the decoder's switch labels are numbered as an expanded copy's.
- #2167: `inlined_7fcac0` (237, one `__inline` shared by Open and Reset) is four plain statics, one per cache, as
  d3d9device.c clears its own caches (D3D9ClearCacheShaders, D3D9ClearCacheMatrix). The 2026-11-18 journal's formula
  (charges - 8 per call - 4 for `!= 0` in 221 to 225) holds: as void functions they're 217 (Open's budget 1295, one
  RwD3D9SetRenderState expansion too many), with closing `return;` 220 (1292). Returning TRUE, as this file's setters
  do, each charged one costs 3 more: 226 - 4 = 222, budget 1290, inside 1287 to 1291.
  *Note (aud58, #4133):* the count and the returns turned out to be chosen by the budget (other mixes fit, and no
  caller reads the `RwBool`), so the split is tagged FAKEMATCH #2167 again and #2167 is open
  ([11-25-1543](../symptoms/2026-11-25-1543-an-inline-budget-that-fits-shows-a-shared-start-was-out-of-line-but-not-how-many-functions-it-was-or-what-they-return.md)).

**Measured** (logging VC6, test files in the agent's scratch):

| Function | References | Size | Offered |
|---|---|---|---|
| `static` | 1 | 250 | yes |
| `static` | 2 (two callers, or twice in one caller, or once plus `&f`) | 250 | no (no `caller` line, not in `left`) |
| `static` | 2 | 166 | yes |
| `static __inline` | 2 | 250 | yes |
| `static`, defined after its callers | 1 or 2 | 130 | yes |

An expanded static whose every reference was expanded leaves no copy in the object. A cache-clearing split's sizes:
render state 97, texture stage 97, sampler 21 (free), material 55; `(RwReal)0` for `0.0f` costs nothing (folded).

**Not landed.**
- #2462 (7fe420's `__forceinline` store helper): the inliner gives no other way. Fog type's copy gets 586 / 23 = 25 for
  its own calls, so a 76-node RwD3D9SetRenderState is refused, and only `__forceinline` or a callee of 40 or less is
  free. Written out (or as a macro) the fog type setter is 378, not 206, and the switch's budget after the six setters
  ahead of ZWriteEnable has to stay in 154 to 220 (SrcBlend and DestBlend expanded, ZWrite, ZTest and ShadeMode not).
  That needs _rwD3D9RWSetRenderState at 564 to 597 nodes (it's 492; its window with the helper is 392 to 511), or the
  fog enable, colour and density setters and TextureAddress/U/V 128 to 194 nodes smaller, with the same code and `$L`
  numbers.
- #3039 and #2864: no same-file static or SDK macro reaches the labels, the join goto or the empty then-arm; the SDK
  objects (d3d9dxttex.obj, babinwor.obj) have no static for them.
