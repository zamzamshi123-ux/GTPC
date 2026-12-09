# A file's enum or static table moved into the function the DWARF puts it in keeps cl 13's bytes

Family: data

**Symptom:** a type or table is at file scope in our .cpp, and libGTASA's DWARF gives it a `DW_TAG_subprogram`
parent: it was declared inside that function.

**Try:** move it in. Under cl 13 it kept every byte in each case tried (ld3 #3413, scp #3422):

- `IPLLoadingStatus` into `CIplStore::LoadIpl` and `LoadIplBoundingBox` (IplStore.cpp:283 and 434), one copy each;
- `FileColSphere`/`FileColBox`/`FileColTriangle` into `CFileLoader::LoadCollisionModel` (FileLoader.cpp:1425-1451);
- `UpgradePrefix` (a typedef of an unnamed struct) into `CAtomicModelInfo::SetupVehicleUpgradeFlags`;
- `ClothesLoadingState` into `CClothes::LoadClothesFile`;
- script.cpp's `ScriptFunction` typedef and `processCommandFuncs` table into `CRunningScript::ProcessOneCommand`
  (script.cpp:4547-4548), the table as a static local:

  ```cpp
  void CRunningScript::ProcessOneCommand()
  {
      typedef Int8 (CRunningScript::*ScriptFunction)(Int32);
      static ScriptFunction processCommandFuncs[] = {
          &CRunningScript::ProcessCommands0To99,      &CRunningScript::ProcessCommands100To199,
  ```

The table's symbol becomes the static local's decorated name, so its config/data row
(`8a6168,...,?processCommandFuncs@?1??ProcessOneCommand@CRunningScript@@QAECXZ@4PAP82@AECH@ZA,108,00`) and its
config/aliases row (`..._opcodeHandlerTable`) were renamed with it. scp's DWARF scan found 40 such types, 18 in game
code; the reverse case (the DWARF at file scope, ours in a function) found none.
