# 2026-12-04: race checkpoints' arrows take their colours before any entry marker (GTA_FIXES, from SilentPatch, sp2, #5007)

**Done.** SilentPatch's "racing checkpoints are now correctly colored even if no enex markers were displayed on-screen
before" (SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as plain source under
`GTA_FIXES` in `C3dMarkers::DirectionArrowsDraw` (specialfx.cpp).

**Cause, in our source.** `DirectionArrowsDraw` (the arrows over race checkpoints) renders the cone clump
(`m_pRpClumpArray[MARKER3D_CONE]`, which is also the arrow's) twice, black and then in the arrow's colour, setting the
material colour with `User3dMarkerAtomicCB` each time. A material colour only shows when the geometry has
`rpGEOMETRYMODULATEMATERIALCOLOR`, and nothing here sets it: `C3dMarker::AddMarker` does, on the geometry of the atomic
it clones, which is shared with the clump. So until a cone or arrow marker (an entry/exit's) had been made, the arrows
didn't take their colours. SilentPatch sets the flag at the first `RpClumpRender` (721520).

**The change.** Under `#if defined(GTA_FIXES)`: the clump's geometry gets `rpGEOMETRYMODULATEMATERIALCOLOR` (a
`RpClumpForAllAtomics` callback, `DirectionArrowModulateCB`, GTA_FIXES only) before that render.

**Checked** by reading, plus a scratch probe (not committed) under wine in the `build.py --nonmatching` exe: at the
Grove Street scene the cone geometry already had the flag in both builds when the scene was set, as the entry markers
around CJ's house had been made by then, which agrees with the cause but doesn't show PC's wrong colours.

**Next.** #5007's list.
