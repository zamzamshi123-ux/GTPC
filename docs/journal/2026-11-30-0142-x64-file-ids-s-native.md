# 2026-11-30: the game's file ids are s_native (#4421)

**Done:** CFileMgr's file ids are `FILE *`s kept in an `int32`, which a 64-bit build would cut in half. They are now
`s_native`: CFileMgr's OpenFile, OpenFileForWriting and OpenFileForAppending and the `id` parameters of Read, Write,
Seek, ReadLine, CloseFile, GetTotalSize, Tell and GetErrorReadWrite; fxUtils' copies; and everything a returned id is
kept in or passed to. That is 70 locals, CGenericGameStorage::ms_FileHandle, jpeg.cpp's gFileId,
CFileLoader::LoadLine, CCamera::LoadPathSplines, CShopping's section readers, CControllerConfigManager's Save/LoadSettings,
CText's ReadChunkHeader and its arrays' Load, CUserTracksStuff::writeSaUtraxDat, and the effects' Load methods
(FxSystemBP_c, FxManager_c::LoadFxSystemBP, the emitters', infos' and interps'). CRopes::FindCoorsAlongRope takes a
`u_native` id, as the rest of CRopes does since #4429. Android has `u_native` for these. PC's are signed `int` in its
labels, so `s_native` (`Int32` to cl) keeps them as they were.

**Learned:** `modern.py --x64` was used to find them: with OpenFile returning `s_native`, every `int32` an id was stored
in gave a 64-to-32 narrowing. Retyping each one moves the narrowing to the next function the id is passed to, until
none are left. A 32-bit `int32` that gets an id some other way, with no narrowing, isn't found like this; none is known.

**Next:** the rest of class B (RenderWare callback data, VehicleModelInfo's stored materials, entity/visibility
handles).
