# A DWARF decl_file for a RenderWare struct or typedef names its home header, ahead of the definer's own header

Family: tools

**Symptom:** a RenderWare type and the global of that type are declared outside their home. The SDK's public
headers don't name a home, and the definer's own header looks like the fallback
([11-24-2045 (homes)](2026-11-24-2045-a-declaration-scanner-row-is-home-in-androids-header-then-the-sdk-modules-then-the-definers-so-a-pc-only-name-in-its-definers-own-header-stays.md)).
dcl3 (#4099) moved `RwRwDeviceGlobals` and `dgGGlobals` that way, from d3d9rendst.h to d3d9device.h, since
d3d9device.c defines `dgGGlobals`.

**Try:** look up the type's `DW_AT_decl_file` in libGTASA's DWARF before falling back:
`llvm-dwarfdump --name=RwRwDeviceGlobals ../gtasa-android/lib/armeabi-v7a/libGTASA.so`. libGTASA's RenderWare is
built from source with full debug info, so a type's decl_file is the header it was defined in. That's the strongest
evidence there is for where it lives. aud52 (#4102) found two:

- `RwRwDeviceGlobals` is in `RWMBR/SDK/driver/common/barwtyp.h`, where Android has it too. aud52 made
  src/RenderWare/driver/common/barwtyp.h with the type and `dgGGlobals`. The units that use it include it, as
  Android's baintogl, baim2dgl and barstate do: d3d9device.c, d3d92drend.c and d3d9rendst.c.
- `RwMatFXInfo` is in `RWMBR/SDK/plugin/matfx/matfx.h`. The SDK's public rpmatfx.h is built from it (its
  `/*---- start: ./matfx.h----*/` line). aud52 made src/RenderWare/plugin/matfx/matfx.h with the type and
  effectPipes.h's six MatFX declarations, and effectPipes.h includes it, as Android's does. Android's own rpmatfx.h is a copy of the
  public header, so a local file of that name would hide the SDK's `<rpmatfx.h>`.

Both moves kept the same bytes. They moved d3d9convrt 8001e0's room from -31..+17 to -31..+22 (aud52's cwprobe
`--full`). The declaration scanner matches only basenames, so it counts these evidence-named homes as rows
(`scan_rw.py`: 69 to 70). Check a row against the decl_file before you count it as not home. The lead left is
effectPipes.h's six `_rpMatFXPipelines*`/`_rpMatFXSetup*` declarations. d3d9/effectPipesD3D9.c defines them, and
Android's home is mbr/effectPipesMBR.h, so on PC that would be a d3d9/effectPipesD3D9.h. The scanner misses them.
rwh (#4105) took that lead and swept the rest of src/RenderWare the same way. The typedef and the body can have
different decl_files, and a decl_file in a .cpp sends a type into its .c
([11-24-2252 (platform header)](2026-11-24-2252-a-renderware-struct-whose-dwarf-body-is-in-libgtasas-platform-header-goes-to-pcs-d3d9-twin-included-right-after-its-typedef-and-a-decl-file-in-a-cpp-sends-a-type-back-into-its-c.md)).
