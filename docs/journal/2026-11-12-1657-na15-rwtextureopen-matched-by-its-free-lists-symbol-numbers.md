# 2026-11-12: _rwTextureOpen matched by where its free lists are declared (na15)

**Done:** measured every draft in Game/FrontEnd, Game/Renderer, Game/Pipes and RenderWare with `try-func.py --flags
/DNONMATCHING`, leaving out na8's and na12's seven and zyqvolt's Sprite and StencilShadows. Closest unclaimed:
`_rwTextureOpen` (7f3ea0, 1 byte), `_rwD3D9CameraClear` (7f7730, 1), `_rwD3D9DecompressDXT3` (81ea70, 6),
`_rwD3D9Im2DRenderOpen` (7fb480, 9), `RwD3D9ChangeVideoMode` (7f8640, 13), `CRadar::DrawEntityBlip` (587000, 15);
`CBrightLights::Render` (7241c0, 2) and `CLines::RenderLineWithClipping` are zsrv's swp's. `_rwTextureOpen` matches
with `_rwTextureFreeList` and `_rwTexDictionaryFreeList` declared right ahead of it (FAKEMATCH #2045).

**Learned:** the byte left (and two relocations the tools count as the same) was which registers the two halves of a kept
`RWTEXTUREGLOBAL` sum load into, and it's VC6's mod-64 temporaries for the free lists' pushed addresses, found by moving
declarations in a scratch copy one at a time (symptom 2026-11-12-1657-vc6-a-kept-plugin-offset-sums-...). The SDK's
batextur.obj is no reference for this function: its `_rwTextureOpen` also calls `_rwCameraValOpen`.

**Decided:** moved the two declarations rather than adding pads, as they're only used there and nothing else in the file
moves; tagged, as the original's numbers came from RW's internal headers.

**Next:** `_rwD3D9CameraClear`'s byte isn't symbol numbers; it follows the swap-chain branch's viewport stores.
