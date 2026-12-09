# 2026-11-11: 751e30 is `RpLightStreamWrite`

## Done

- Relabelled 751e30 (208 bytes) from `_RwLightStreamWrite` to `_RpLightStreamWrite`: the asm file, its label, its one
  caller (`0074aea0`, `extern` and `call`), its `config/link.txt` line, its `config/functions.csv` name and its row in
  `config/labels/RenderWare/world/balight.csv`. No alias row mapped either name. The link is unchanged.
- The function writes an `rwID_LIGHT` (0x12) chunk header sized by `_rwPluginRegistryGetSize(&lightTKList, light) + 0x30`
  (RpLightStreamGetSize inlined), then an `rwID_STRUCT` chunk of 0x18 bytes, the radius, colour, minusCosAngle and
  `(type << 16) | flags`, then `_rwPluginRegistryWriteDataChunks(&lightTKList, ...)`, returning the light or NULL. That's
  `RpLightStreamWrite` in rpworld.h; the SDK has no `RwLightStreamWrite`, and rpworld.lib only has `_RpLightStreamWrite`.
  `config/matched/RenderWare/world/balight.csv` already had the draft as `_RpLightStreamWrite`.
- Matched `ClumpLightStreamWrite` (74aea0, #337): its bytes were already the original's, and it failed only the name
  check on its call to 751e30 (rw11's finding).

## Next

- `RpLightStreamWrite` itself stays a draft in `src/RenderWare/world/balight.c`: its three failed calls each get their
  own epilogue in the original, and cl sends them all to one (the comment by the draft, #345).
