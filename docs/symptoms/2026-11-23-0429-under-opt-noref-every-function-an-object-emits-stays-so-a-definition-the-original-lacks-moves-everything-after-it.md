# Under /OPT:NOREF every function an object emits stays, so a definition the original lacks moves everything after it

Family: tools

**Symptom:** with `link7.py --emulate-order`, the first function LINK puts elsewhere than the original is ColBox.cpp's
first (40ede0, 0x70 late): streaming.cpp emits `CStreamingInfo::SetNext` and `SetPrev` (0x30 and 0x40), which nothing
calls and the original hasn't anywhere. ld only places what config/ names, so a function cl emits that the original
didn't have costs nothing there; LINK's `/OPT:NOREF` (the original's) keeps every COMDAT an object has. Android
defines both in streaming.cpp for `SortRequests`, which PC hasn't. 15 more such functions (0x180 bytes) are left, most at the
end of their objects' runs: carctrl.cpp's `CMaths::Clamp`, Automobile.cpp's `CVehicle::ReduceVehicleDamage` and
`DotProductUnbracketed`, Pad.cpp's `CPad::GetFunctionKeyJustDown`, Camera.cpp's `CCamera::SetCamDirectlyBehind`,
font.cpp's `CFont::GetHeight`, script11.cpp's `CAnimBlendAssociation::GetCurrentTime`, AnimBlendHierarchy.cpp's
`CAnimBlendSequence::KeyFramesInBlock`, AEVorbisDecoder.cpp's `CAEDataStream::GetID`, Frontend.cpp's `KeepIt`,
Frontend_PC.cpp's `CPad::GetLeftArrow`, GenericGameStorage_overlap.cpp's `LoadDataFromWorkBuffer`,
CustomCarEnvMapPipeline.cpp's `IsGeometryFlagSet`, TaskCarUtils.cpp's `CMatrix::GetRight` and libpng's
`png_mmx_support`. Each has only its object's `.debug$F` pointing at it: an inline function cl wrote out though
every call was inlined, or one the original's file never defined.

**Try:** list them as the symbols of LINK's map at an address where the reference link's map has none of the names.
A definition no PC function uses and Android has for a function PC hasn't goes (streaming.cpp's two, #3736). An
inline written out needs the source's order to make cl not write it, as the original's didn't.
