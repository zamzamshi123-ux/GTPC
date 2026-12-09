# 2026-12-04: dirty cars get clean (GTA_FIXES, from SilentPatch, spE, #5007)

**Done.** SilentPatch's "dirty cars are now able to get clean (like in the 1.01 patch)" (SilentPatch for GTA SA, MIT, by
Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CVehicleModelInfo::FindEditableMaterialList` and `CCarFXRenderer::RemapDirt`.

**Cause, in our source.** `CVehicle::Render` calls `CCarFXRenderer::RemapDirt(pModelInfo, dirtLevel)` before each
vehicle's render, which gives the model's dirt materials (`m_aDirtMaterials`) the dirt texture of the vehicle's level,
one of the 16 copies `CCarFXRenderer` makes of "vehiclegrunge256". But PC's `FindEditableMaterialList` only resets
`m_lastCol`: nothing fills `m_aDirtMaterials` (Android's walks the clump and the extras for "vehiclegrunge256"
materials), so `RemapDirt` finds none, and every car shows its model's own dirt texture whatever its dirt level, a
car washed or resprayed included.

**The change.** Under `#if defined(GTA_FIXES)`: `FindEditableMaterialList` puts the clump's and the extras'
"vehiclegrunge256" materials into `m_aDirtMaterials` in order, as Android's does, up to its 32 slots, and clears the
rest; `RemapDirt` goes through them up to the first empty slot. SilentPatch keeps 30 in place and allocates any more;
the stock models' DFFs (gta3.img) have 27 such materials at most (stretch), so the 32 slots are kept and no allocation
is needed. The model info's layout doesn't change.

**Checked:** `build.py --nonmatching --fixes` compiles and links it; the matching gates are unchanged. Not tried in
game.

**Next.** #5007's list.
