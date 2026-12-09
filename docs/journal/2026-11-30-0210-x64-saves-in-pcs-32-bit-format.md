# 2026-11-30: the ports' saves in PC's 32-bit format (#4421, class D)

**Done:** the user's decision on #4421 was that the ports read and write PC's 32-bit save format, so saves move between
the PC exe and the ports. Under `GTA_PORT`, the five structures PC writes whole go through 32-bit serialise
structures in src/Game/Core/Arch64Serialize.h (Android's file name: its arm64 build does the same). That header is
read only by port builds. The structures:
- CPedSaveStructure's weapons are `CWeaponSaveStructure`s (Android's class, its effect pointer as 32 bits).
- CVehicleSaveStructure's matrix is a `CMatrixSerialize`.
- `CRunningScriptSerialize`, `CPickupSerialize` and `sRadarTraceSerialize` are written and read in place of the
  objects themselves.

The serialise structures have PC's layouts, not Android's: PC's CRunningScript has 34 locals, Android's 42. `static_assert`s
check them against PC's sizes: 0x18c and 0x68 for the save structures, 0xe0, 0x20, 0x28, 0x1c and 0x48 for the
rest. The matching builds see none of it, as every change is behind `#if defined(GTA_PORT)`.

**Learned:**
- **The script's base address must be PC's.** PC's CTheScripts::Load takes BaseAddressOfThisScript from the save, and
  only the list pointers, PC and stack are rebuilt. PC's value is an address in CTheScripts::ScriptSpace, at 0xa49960
  in the exe (config/labels: `__placed_da43c78` + 0x5ce8). So the ports write the base, PC and stack as PC's address of
  the same byte (`ScriptPointerToPC`) and turn the base back on load. Android's arm64 build keeps the new script's own
  base, which a PC exe reading its save wouldn't have.
- **The other pointers carry no address.** The pickup's object pointer is only tested (CPickups::Load makes the object
  again). The radar trace's pEntryExit holds a pool index + 1 when it is saved. The weapon's effect system and the
  matrix's RwMatrix aren't read back.

**Next:** the rest of class B, then E (the file formats read in place).
