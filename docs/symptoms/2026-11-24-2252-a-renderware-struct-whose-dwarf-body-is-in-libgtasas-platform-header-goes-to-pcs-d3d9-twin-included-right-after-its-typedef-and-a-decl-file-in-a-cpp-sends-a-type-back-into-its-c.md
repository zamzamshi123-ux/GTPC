# A RenderWare struct whose DWARF body is in libGTASA's platform header goes to PC's D3D9 twin, included right after its typedef, and a decl_file in a .cpp sends a type back into its .c

Family: tools

**Symptom:** a RenderWare struct is defined in the plugin's generic header (effectPipes.h, skin.h), or a type sits in
a module header that nothing else reads. libGTASA's DWARF names a home for it
([11-24-2113 (decl_file)](2026-11-24-2113-a-dwarf-decl-file-for-a-renderware-struct-or-typedef-names-its-home-header-ahead-of-the-definers-own-header.md)),
but the home is a platform header PC doesn't have (libGTASA's RW is the MBR/OpenGL build), or a .cpp file.

**Try:** read the typedef's `DW_AT_decl_file` and the struct body's separately. They can name two headers. rwh
(#4105) swept every src/RenderWare declaration against them (`~/.cache/gtasa-pc/fm/rwh/kit/`: `dwidx.py` indexes the
DWARF dump by name, `decls.py` lists every struct, typedef, function and extern in the headers and .c files,
`evidence.py` adds the decl_file, the SDK's derived-from lines and Android's RWMBR declarations, and `definer.py`
checks a function's header against its defining file). It moved 15 groups, all with the same bytes:

- **Body in the platform header, typedef in the generic one.** In libGTASA, `MatFXBumpMapData`'s and `MatFXDualData`'s
  typedefs are in effectPipes.h (its lines 32 and 54) and their bodies in mbr/effectPipesMBR.h (48 and 61).
  `SkinPlatformData`'s and `SkinGlobalPlatform`'s typedefs are in skin.h (54, 55) and their bodies in mbr/skinmbr.h (30,
  36). PC's twin of an mbr/ header is the d3d9/ one, so the bodies went to a new plugin/matfx/d3d9/effectPipesD3D9.h,
  with effectPipes.h's six `_rpMatFXPipelines*`/`_rpMatFXSetup*` functions (Android's effectPipesMBR.h:47-52), and to
  d3d9/skind3d9.h. The typedefs stay. The generic header includes the platform header right after them: effectPipes.h
  after MatFXDualData's typedef and before the effect union (effectPipes.h:40-47), as the DWARF's lines order them, and
  skin.h after its two typedefs (skin.h:53-57).
- **A decl_file in a .cpp.** `rwPathCallBack`, `imageReadData` and `_rwImage` are in baimage.cpp (69-79) in
  libGTASA, `_rwvoidptr` in bastream.cpp (76-77), and `P2MemoryLimits` and `TopSortData` in p2define.cpp (50-58). So
  they went from our headers into baimage.c, bastream.c and p2define.c, even where Android's header has them. Android's
  headers aren't the original's here, and the DWARF is.
- **A decl_file in the module header.** `RwStandard` went to barwtyp.h (69-70, after RwRwDeviceGlobals) and
  `rpMaterialGlobals` to bamateri.h (37-38), which removed bamateri.c's and baworld.c's copies.
- **No twin at all.** The skin plugin's D3D9-only functions went to a header named after their defining file
  (skind3d9plain.h, skind3d9pipesshared.h, skind3d9instance.h), as the folder's skind3d9generic.h already was and as
  Android's skin2/mbr has one header per .cpp. `_rpSkinPipelinesCreate`/`Attach` are Android's skinmbrmatfx.h, whose
  PC definer is skind3d9plain.c.

`_rwDeviceGetHandle` went to the driver's d3d9device.h, as Android's is in its driver's baintogl.h
([11-24-2252 (driver header)](2026-11-24-2252-androids-badevice-cpp-includes-its-driver-header-so-a-core-renderware-unit-including-d3d9device-h-for-a-driver-function-follows-android.md)). rwh also added `_rwMatrixSetOptimizations` to bamatrix.h (Android's bamatrix.h:95; rwplcore.h's `RwMatrixOptimize`
macro names it), rwm's lead from
[11-24-2113 (VC6)](2026-11-24-2113-vc6-count-windows-wrap-mod-64-too-so-measure-a-renderware-home-by-a-pad-sweep-at-the-home-header-with-the-move-applied.md).
The RW rooms after #4105 are d3d9convrt -31..+20, batextur -9..+3, bamatrix -18..+17 and baclump -9..+14 (rwh's and
aud54's cwprobe `--full`; aud54's pad sweeps at the bamatrix.h, baclump.h and batextur.h anchors agree, with no gaps).
The game's rooms didn't move.

Left: `rxReq`, `RwReqEntry` and `RwScopeTrace` are in p2core.h in libGTASA (its lines 182-188 for the typedefs, 263, 278
and 348 for the bodies), but stay in p2define.h (p2define.h:14-47). baclump.c reads p2core.h (Android's include,
#4103), the move is about +21 in its stream, and a 64-shift pad sweep with it applied keeps RpClumpClone (749f70)
only at +33..+56. Nothing backed pays that yet. Two folder leads need config path changes: the SDK's rpskin.lib keeps
ssematbl.c and x86matbl.c in plugin/skin2/win/, and rpworld.h names world/pipe/p2/d3d9/{native,wrldpipe}.h, where ours
are in mbr/.

aud54 audited #4105 and found it right. All 20 names agree with libGTASA's decl_file and with Android, and Android's
lines come from its own "from source" commits, not a PC-forms wave. No struct body is defined twice. Three nits were
left. skind3d9.h's comment reads as if Android's skin.h included skinmbr.h after the typedefs, but Android's includes
it at its line 6, and only ours comes after them. bamateri.c includes bamateri.h after its rcsid line, and moving it up
measured byte-neutral. effectPipesD3D9.h needs effectPipes.h's MatFXDualData typedef first, as Android's MBR header
does.
