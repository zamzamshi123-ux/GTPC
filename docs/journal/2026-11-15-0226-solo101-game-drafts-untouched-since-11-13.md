# 2026-11-15: solo101, the game drafts nobody had worked since 2026-11-13

**Done:** listed the 81 game drafts (config/matched's `nonmatching` rows under Game; no file in src/Game has an
`#ifdef NONMATCHING` block without one) and dated each by `git blame` over its definition and comment. Sixteen were last
touched on 2026-11-13 or before. Dropped: the audio ones (zyqvolt: FillBuffer, UpdateVirtualChannels, readAudioStreams),
WaterLevel's RenderHighDetailWaterRectangle_OneLayer (#287) and StencilShadows' two (Sprite.cpp, #300), all zyqvolt's,
and DrawBlips and FindWeaponLockOnTarget (solo94's). That left eight, claimed on #93, #89, #299, #226 and #10:

- `D3D9RasterClearGeneric` (4caea0): 105 -> 39 masked instructions. Each case declares its own locals (the original's
  three `d3dColor` slots), which gives the 0x50 frame; the texture case's ColorFill path leaves by a `break` to a
  `return TRUE` after the switch, so cross-jumping keeps its copy and the camera texture case jumps into it; and the
  palette search reads through `entry = &palette[i]`, which gives the loop's pointer the original's bias (entries + 6).
- `CShadows::CastShadowEntityXY` (7086b0): 41 -> 19. libGTASA's line table has the world transform's x line reading
  `pToList[C].x` (3040's first `*` is 15 columns after its `=`), where Android's text and ours used TempListX; that
  reference less put TempListX in the original's slot, and every slot now matches. Android's text has the other form,
  so that's one for an Android issue.
- Unchanged, with nothing to add to their notes: `_rxD3D9VideoMemoryRasterListRestore` (4cc970: in a scratch file a
  format local set before the switch gives the original's `mov ah` and `shr eax, 15` exactly, but before the jump
  table, and cl folds it again once the local is set in the case, as the note already says), `rwD3D9RasterCopyQuad`
  (4caae0), `SetupVehicleUpgradeFlags` (4c4570: a table pointer, an index walk and a pointer walk all fold the first
  NULL test in a scratch file), `ConvertBufferToObject` (40c6b0: line-diff with a prelude shows only the PC-only
  texture-dictionary code apart from Android's), `RenderStoredShadows` (70a960) and `RenderSkyPolys` (714650).

**Learned:** two symptoms (docs/symptoms/2026-11-15-0226-*): one variable in three slots is three variables, so declare
them per case; and an unrolled loop's pointer one element off is an element pointer local. ClearGeneric's remaining
`return result` is `test edi, edi; jne` to the zbuffer case's TRUE exit in the original: `if (result) break; return
FALSE;` gives that tail but breaks the cross-jump into the texture copy (59), and `if (result) return TRUE; return
FALSE;` is if-converted to `setne` (41).

**Decided:** the drafts stay drafts; each comment has a dated paragraph with what's left.

**Next:** ClearGeneric's ebp (the original keeps the current raster target there from the lock to the unlock and reads
pixels from memory, where cl colours the target's range `memory`, weight -4) and CastShadowEntityXY's four Point-first
sums, whose order is C2's second commute of two address temporaries.
