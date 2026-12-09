# VC6 needs no argument copies, do-whiles or external file statics

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: locals

**Symptom:** a matched function in a RenderWare file built with VC6 (#1832) carries a FAKEMATCH for one of cl 13's
needs: an argument copied to a local to free its slot (`RwStream *stream = streamArg;`, #563, #642, #674), a `for` loop
written as `if`/`do`-`while` because cl 13 unrolled it (#521, #440), a file's static data declared `extern` because cl 13
kept a static's value in a register across stores and calls (#967, #1055, #763), a plugin's callbacks external because
their only user was a draft (#649), or a function marked `__forceinline` because cl 13 wouldn't inline it (#473).

**Try:** the plain form. Under VC6 SP5 with the Processor Pack each of these matched with the rest of its file:

- the argument used directly, no copy: `RwCameraStreamRead`, `addNativeTextureSize`, `RpLightStreamRead`,
  `_rwPluginRegistryReadDataChunks`, `RxPipelineInsertDebugNode`, `_rwFrameListInitialize`, `BMPWriteRow`. VC6 reuses
  the argument's slot by itself.
- a plain `for (i = 0; i < N; i++)` over a constant count: `UVAnimSize`, `RpMaterialUVAnimApplyUpdate`,
  `_rpGeometryNativeSize`, `_rpWorldSectorNativeSize`. VC6 keeps the loop.
- `static` data, as in the SDK's objects: D3D9lights.c's fourteen, wrldpipe.c's three, d3d9rendst.c's
  `LastMaterialFlags`, effectPipesD3D9.c's `VideoCardSupportsMultitexture` and `VideoCardSupportsMultiplyAdd`, and
  batextur.c's `textureModule`. Each needs its alias row renamed to the `__local_src_<path>_` symbol.
- `static` callbacks once their user is accepted (rpanisot.c, after #1839 accepted `RpAnisotPluginAttach`).
- a plain extern function for `RpWorldRemoveAtomic` and `RpWorldRemoveLight`, which VC6 inlines into
  `WorldRemoveClumpAtomic` and `WorldRemoveClumpLight` whether it's defined before or after them.
- `static` for `CameraUpdateZShiftScale` (bacamera.c, #458), which VC6 calls with its argument pushed.
- a field read each time where cl 13 needed it in a local: Android's `req->numused` in `_ReqSearch4Cluster` (p2dep.c,
  #822), and `triangle->vertIndex[0]` and `[1]` in `RpBuildMeshGenerateTriStrip`'s degenerate test (bameshop.c, #1788).
- a static helper returning `NULL` from both failure paths, as Android's `openglMatFXWorldSectorPipelineCreate` does, for
  a redundant `pipe = NULL;` (#1055, `_rpMatFXPipelinesCreate`): VC6 inlines the helper and gives the original's zeroing
  on both paths.

It doesn't always hold. These stay as they were under VC6:

- `_rwD3D9LightsEnable`'s `do`-`while` (#1032): a `for` gives `jbe` where the original has `je`.
- `_rwD3D9LightDirectionalEnable`'s `__forceinline` (#1032): plain, defined before or after `_rwD3D9LightsGlobalEnable`,
  it isn't inlined. `__inline` ahead of the caller matches, but VC6 then emits it ahead of `_rwD3D9LightsGlobalEnable`
  where the SDK's object has it after.
- d3d9rendst.c's five setters (#967): as statics VC6 inlines them all into `_rwD3D9RWSetRenderState`'s draft, where the
  original calls them, and the matching build drops them.
- `CameraUpdateZShiftScale`'s `switch` (#459), `RpUVAnimKeyFrameStreamGetSize`'s two statements (#523), `_rwSListToArray`'s
  second `cpNew = NULL` (#496), `_rwStreamInitialize`'s `result = NULL` at the top (#438) and `_rwCPUHave3DNow`'s signed
  `features` (#1772): Android's or the unsigned form still differs.
