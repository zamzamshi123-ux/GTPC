# Under the precompiled header, zero-initialised globals follow the plain ones in definition order

Family: data

**Symptom:** a file's `.bss` under `/Yu` is its plain globals in reverse definition order, as
[decompiling.md](../decompiling.md#the-original-was-built-with-a-precompiled-header) says, except for a run near the end
(just before the header constants) whose members are in the order Android defines them, not reversed. Often they're
counters and flags (`ms_numCutsceneObjs`, `bInteriorBeingBuilt`), and Android's text has no initialiser on them.

**Try:** give each one of the run `= 0` (or `= false`, `= NULL`). cl 13 under `/Yu` lays out a global with an
initialiser of zero in `.bss` too, but after the plain ones, in definition order, ahead of the dynamically initialised
header constants. Measured with bss-order.py (dat7, 2026-11-20):

- **pathfind.cpp** (96ea98-977b9c): Android's definitions in Android's order, with `= 0` on `bDontBuildPaths`,
  `DetachedInfoForTileCars`, `DetachedInfoForTilePeds`, `TempExternalNodes`, `NumDetachedPedNodeGroups`,
  `NumDetachedCarNodeGroups`, `NumTempExternalNodes`, `gNeedExtraPaths` and `bInteriorBeingBuilt`, give the original's
  `.bss` to the byte: `DummyResult2` (96f010), `DummyResult` (96f014, as a `short` takes 4 bytes' alignment),
  `bDontBuildPaths` packed after it (96f016, the one the PC's ReadIniFile writes), the five unread dwords, then
  `NumTempExternalNodes` (96f02c), `gNeedExtraPaths` and `bInteriorBeingBuilt` (96f030, 96f031). Without them,
  `bInteriorBeingBuilt` and `gNeedExtraPaths` come out next to `InteriorIDBeingBuilt`, and `NumTempExternalNodes` and
  the others reversed.
- **CutsceneMgr_overlay.cpp** (bc1cf8-bc4040): the twelve at bc3fe0-bc4006 (`ms_cutscenePlayStatus` to
  `bCameraAvailable`) are Android's definition order, after the reversed arrays. `= 0` on those twelve gives it.

**Not this:** a run that comes after the dynamically initialised globals (a constructed array, a `CVector` built from
others) isn't initialised globals. It's function statics, which get sections of their own after the file's. Where one
function reads each of them, a `static` in that function gives it (StencilShadows.cpp's `nStencilShadowSlot` and
`nStencilShadowFrame` at c6a898, TexturePool.cpp's two `ToEmpty` counters at c87fe0, Automobile.cpp's
`fLineColChangeOffset` and `fSteerSquared`, ClothesBuilder.cpp's `n`). A global made a function's static needs its
`config/aliases` row renamed to the `__local_<unit>_?name@?1??function...` form, or the link fails on it.

**After a file static too (nmx, #3754):** a plain global defined after a file-scope `static` still lands ahead of
it, and `= 0` puts it after. Collision.cpp defines `static bool gbTryDoubleSidedCollision;` and then libGTASA's
`gTopSphereCastTest` (DWARF Collision.cpp:7620; Android's :2851 has no initialiser). Plain, it came out at offset 0
of the file's `.bss`, or ahead of the static. `bool gTopSphereCastTest = false;` puts it at 9655e5, right after the
static, where the original has it and Camera.cpp reads it (Collision.cpp:52-56). An initialiser that only the `.bss`
layout backs gets a plain note (class K, #3296's 14:41Z ruling). try-func didn't show the move. Only build.py's
section-size check and the kept object's symbol table did
([11-21-2238](2026-11-21-2238-try-func-doesnt-check-a-data-sections-size-or-where-a-global-lands-in-it-so-read-the-kept-object.md)).
