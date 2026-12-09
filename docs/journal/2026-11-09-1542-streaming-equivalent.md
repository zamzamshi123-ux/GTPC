# 2026-11-09: Thirteen CStreaming drafts as equivalent (#10)

**Done:** recorded with `--equivalent`, all moved by the crack (config/rewritten.csv): `AddImageToList` (407610),
`ClearFlagForAll` (407a40), `GetDefaultCopModel` (407c00), `IsCarModelNeededInCurrentZone` (407dd0), `RemoveCarModel`
(4080f0), `sub_409a90`, `StreamCopModels` (40a150), `StreamFireEngineAndFireman` (40a400), `RemoveCurrentZonesModels`
(40b080), `StreamOneNewCar` (40b4f0), `StreamPedsIntoRandomSlots` (40bda0), `RemoveAllUnusedModels` (40cf80) and `ReInit`
(40e560). Their drafts' comments already said only padding or encodings differed; `sub_409a90`'s said 265 bytes differ,
but the instruction-by-instruction comparison finds nothing outside the crack's forms, so its comment is rewritten.
Source otherwise unchanged but for leaving `NONMATCHING`.

**Left:** the rest of #10's drafts (register swaps, a rotated frame, GetNextFileOnCd's tail jump), as before.
