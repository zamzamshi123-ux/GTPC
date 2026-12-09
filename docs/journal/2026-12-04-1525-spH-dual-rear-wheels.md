# 2026-12-04: dual rear wheels show (GTA_FIXES, from SilentPatch, spH, #5007)

**Done.** SilentPatch's dual rear wheels fix and its fix for trailers with them (SilentPatch for GTA SA, MIT, by
Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CVehicleModelInfo::PreprocessHierarchy`.

**Cause, in our source.** For a model whose handling has `MF_DOUBLE_REAR_WHEELS` (the Yosemite, the Tanker and
others), `PreprocessHierarchy` gives each wheel but `CAR_WHEEL_RF` and `CAR_WHEEL_LF` a second clone of the wheel, on
a frame of its own under the wheel's: `RwMatrixSetIdentityMacro` on its matrix, then `pos.x = -0.25 * 1.15`. The
macro also marks the matrix as the identity (`rwMATRIXINTERNALIDENTITY | rwMATRIXTYPEORTHONORMAL`), and nothing
clears the mark after the move, so RenderWare takes the frame for the identity, skips the offset, and the second wheel
is drawn inside the first (the original's `or edx, 20003h` at 4c9290, which SilentPatch turns into an `and` with the
mark's complement). A trailer's front wheels are its `CAR_WHEEL_RF`/`LF` too, so a trailer with the flag doubled only
its rear ones; the parent wheel (`wheel_rf_dummy`, which keeps its own atomic) is never doubled.

**The change.** Under `#if defined(GTA_FIXES)`: the second wheel is made after either branch (the cloned wheels and
the parent wheel), its matrix's identity mark cleared with `RwMatrixUpdate` after the move, and for a trailer every
wheel is doubled, as SilentPatch's two jumps do.

**Checked:** `build.py --nonmatching --fixes` compiles and links it; the matching gates are unchanged. Not tried in
game.

**Next.** #5007's list.
