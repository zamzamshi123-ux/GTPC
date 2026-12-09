# 2026-11-30: pointers kept in 32-bit slots, the game's side (#4421, class B)

**Done:** the places where the game keeps a pointer in a 32-bit integer and would lose half of it on a 64-bit build:
- `MoveGeometryMemory` (Game.cpp) relocates a moved geometry's arrays by an `int32` offset of `int32` addresses. It now
  uses `s_native`.
- `CClumpModelInfo::m_animFileIndex` holds the anim file's name (`new char[]`) until `ConvertAnimFileIndex`. It is
  `s_native` now. CVehicleModelInfo's `char *` one takes its index through `s_native`. `GetAnimFileIndex` stays an
  `int32` virtual, as it returns an index; its two inline bodies are unchanged (see below).
- The frame visibility plugin's `m_hierarchyId` holds a CClumpModelInfo pointer for a clump's root frame
  (`SetClumpModelInfo`). It and `Set/GetFrameHierarchyId` are `s_native`.
- `SetEditableMaterials`/`ResetEditableMaterials` store each material value's address in a `uint32`, and its old word,
  which is half of a texture pointer on 64-bit. Under `GTA_PORT` each save is three `u_native` words, as Android's: the
  address, the size (a pointer's, else PC's 4) and the value. The array grows to 768 to match.
- `CVehicle`'s winch rope id was a `UInt32` while `FindRope` gets `(u_native)this + 29`. It is `u_native`, as the rope
  ids are since #4429.

All of it is `Int32`/`uint32` to cl 13 or behind `GTA_PORT`.

**Learned:**
- **A cast is a symbol:** an extra cast in a header's inline moves the count-fragile functions, where a macro doesn't.
  `return (int32)m_animFileIndex;` in ClumpModelInfo.h's GetAnimFileIndex, and `(int32)(s_native)` in
  VehicleModelInfo.h's, flipped Stats 55a780 and PedGroup 5f8180 in the link (3 and 9 bytes). Without them it matches. A
  port fix in a header may swap one cast's type for another, but must not add one.
- **Harmless:** the rest of the pointer-to-int casts are ids or hashes that only need to be the same each time: the
  pickups' and entities' flicker phase, the random seed, the skidmark and water-cannon ids, the script sphere id,
  CustomBuildingDNPipeline's frame hash, font.cpp's alignment tests, cargen's index from a pointer difference, and
  osw.cpp's keyboard layout. Integers passed through `void *` callback data and back (alpha, ids) survive the round
  trip. text.cpp's key array and the binary IPL's offsets are class E: file formats read in place.
- **Not caused here:** plain `modern.py` (x86) now fails in AEUserRadioTrackManager.cpp. `CFileMgr::GetCurrentDirectory`
  is renamed by windows.h's macro, which the precompiled header now gives it (main since #4431).

**Next:** RenderWare's side of class B: the heap and skin alignments `((RwUInt32)p + n) & ~n`, d3d9dxttex's pixel
pointers and native.c's material index. Then class E.
