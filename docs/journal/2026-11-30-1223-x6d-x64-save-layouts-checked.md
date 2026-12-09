# 2026-11-30: every saved structure checked against PC's 32-bit layout (#4468, x6d)

**Done:** #4437 put the five structures whose layout a 64-bit build changes (CRunningScript, CPickup, sRadarTrace,
CWeapon in CPedSaveStructure, CMatrix in CVehicleSaveStructure) through PC-layout serialise structures. This checks
everything else a save or gta_sa.set holds, and finishes the leftovers:
- CTheScripts::Save's PC and stack offsets (savegame_overlay.cpp) are cast to `Int32`, the pointer difference's own
  type on PC (`ptrdiff_t` is `int` there), so a 64-bit port narrows them on purpose to the 32 bits PC saves.
- CRadar::Save's pool index + 1 kept in `pEntryExit` goes through `s_native` (the index's own `int32` on PC).
- Under `GTA_PORT`, `static_assert`s on PC's sizes for every other structure written whole: CDamageManager,
  CObjectSaveStructure, CPlayerPedDataSaveStructure, CPlayerInfoSaveStructure, CZone, CZoneInfo, CStoredCar,
  CSaveGarage, script_brain_struct, connect_lods_objects, anim_group_attached_to_char, CNodesSwitchedOnOrOff,
  CGangWarsSaveStructure, CGangInfo, CCarGenerator, TSpecialPlate, CSetPiece, CStuntJump, C3dMarkers::user3dMarkers
  (savegame_overlay.cpp); CSimpleVariablesSaveStructure and SYSTEMTIME (GenericGameStorage_overlap.cpp);
  CControllerConfig, the record gta_sa.set repeats (ControllerConfig.cpp).
- Arch64Serialize.h's CMatrix copy casts its destination to `void *` (clang's -Wnontrivial-memcall: only the floats
  are copied).

**How it was checked:** clang's record layouts (`-Xclang -fdump-record-layouts-simple`, size and every field offset)
of PC (i686 Windows, no `GTA_PORT`) against three port targets with `GTA_PORT`: x86_64 Windows (LLP64), i686 Linux
(the Linux port today: 4-byte alignment of 64-bit members, GCC bitfields) and x86_64 Linux (LP64: `long` is 8 bytes,
`wchar_t` 4). Every structure above has PC's size and offsets on all three; so do the five serialise structures. For
the values saved one by one, each `SaveDataToWorkBuffer`/`LoadDataFromWorkBuffer` call's `sizeof` (174 of them) and
literal size was probed on the same targets: none changes. The settings file's other fields are fixed-width
(`int8`, `bool`, `int32`, `RwInt32`, `float`). The asserts were seen to pass on all four targets and to fail when one
size is wrong. The matching builds see none of it.

**Learned:**
- Outside the five #4437 handled, nothing PC saves whole holds a pointer, a `size_t` or a `long`; the saved types are
  all `dma.h`'s fixed-width ones (`Int32` is `int`, and RenderWare's `RwInt32` is `int` too), so LP64 Linux needs
  nothing more than x64 Windows does.
- The files the game writes besides saves keep their layouts as well: the user tracks' `tUserTrackInfo`, the
  collision cache's `CColAccelItem`/`CColDefAccelItem`/`CIplAccelItem`/`IplDef`, and the replay's packets.

**Not tested at run time:** no port links yet, so no save has been written by a 64-bit build. Writing one from each
side and loading it on the other is what's left of #4468 once a port runs.
