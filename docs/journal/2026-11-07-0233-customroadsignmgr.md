# 2026-11-07: CCustomRoadsignMgr

**Done:** 13 of the 14 functions of `src/Game/Renderer/CustomRoadsignMgr.cpp` from source (#293), with
`CreateRoadsignAtomicA` a draft. The placeholders are Android's statics and members: `sub_6FE1E0` `RenderTest`, `nullsub_441`
`DebugDrawInternalTexture`, `sub_6fe200` `SetTextureMatCB`, `sub_6fe220` `SetMaterialAlphaCB`, `sub_6FE240` `SetAtomicAlpha`,
`sub_6fe260` `getCharPXPY`, `renderRoadsignText` `drawPlateTextEE` and `sub_6ff350` `RenderRoadsignAtomic`. The label
`_renderRoadsignText` was renamed to `_ZL15drawPlateTextEEPciP8RwRasterPtS1_` for the name check. `_rasterRoadsignfont` is
the static `pLockedCharsetRaster`.

**Learned:** PC's code differs from Android's in places. `Shutdown` also clears `unk_c3ef8c` and unlocks the charset's
palette, though nothing in this build sets it. `getCharPXPY` returns the cell, takes the letter in `al` as a `static`, and
`drawPlateTextEE` scales it, sets `PX` and `PY` to 1 first, reads the global for each letter, copies with four pointer
increments and doesn't set `rwRASTERDECALZ`. `CreateRoadsignTexture` checks the charset raster on its own and makes a
plain 8888 raster. `CreateRoadsignAtomicA` can't have used `CRGBA`'s constructor, which is out of line in `color.cpp`, so
the colour is an `RwRGBA`. Its prelit colours are set blue first, the 3-line sign's third line is multiplied by a `double`
-1.5, and the vertex adds read `vertex + trans`. `RenderRoadsignAtomic` renders in each branch.

**Decided:** `CreateRoadsignAtomicA` stays a draft after about 25 tries. Only the x87 operand order of the translation's
register-register adds differs, and cl gives the same order for every form of the add that was tried.

**Next:** that operand order. CustomCarPlateMgr (#292) has the same `drawPlateTextEE`/`getCharPXPY` pair.
