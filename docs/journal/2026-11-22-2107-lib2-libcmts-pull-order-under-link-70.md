# 2026-11-22: #3752 (lib2) LIBCMT's pull order under LINK 7.0

**Done:** what made LIBCMT's members come in another order than the original's, found with LINK's `/VERBOSE`
(`Found`/`Loaded`), fixed where the evidence says:
- **libcpmt first.** 821195's `operator new[]` is LIBCPMT's `newaop.obj` (the same 5 bytes as LIBCMT's `new2.obj`,
  which its row named): the original's C runtime starts with LIBCPMT's newaop, newop, string and nomemory, then
  LIBCMT's fpinit. LINK searched libcpmt before LIBCMT, so the first object's `/DEFAULTLIB`s named libcpmt first, which
  is what a C++ header's `#pragma comment(lib)` gives. Building.cpp, the first object, reads `<clocale>` instead of
  `<locale.h>` (its comment already said a header of the original's brought LOCALE.H in, which one unknown); the bytes
  are the same, and LINK no longer pulls LIBCMT's `new.obj`.
- **The old CRT names.** The original's `strnicmp.obj`, `strlwr.obj`, `getcwd.obj`, `chdir.obj` and `strupr.obj` come
  in LIBCMT's last run, after OLDNAMES, and its `stricmp.obj` after `_ctype.obj`: the game called them as `strnicmp`,
  `strlwr`, `getcwd`, `chdir`, `strupr` and, in every object before the first direct reference, `stricmp`. IplStore,
  ColStore, entryexits, gangwars, garages, pickups, script3/10/11/12, ClumpModelInfo, VehicleModelInfo,
  FileLoader_overlay, CutsceneMgr(_overlay), gridref, Frontend_PC, FileMgr and General.h's CGeneral::faststricmp use
  the old names; config/aliases/ names what they ask for.
- **AEWMADecoder.cpp's duration** is `cnsDuration / 10000`, a QWORD, which calls `__aulldiv` as the original does:
  `(LONGLONG)` asked for `__alldiv`, which config/aliases joined to `_div64` (`__aulldiv`) and LINK pulled `lldiv.obj`
  for.
- **Rows:** 827f2c-827f4b (`_get_int_arg`, `_get_int64_arg`, `_get_short_arg`) are output.obj's statics (sections 14,
  17, 20), not cprintf.obj's. link7.py's FUNCLETS, where .text proper ends, is 837170, not 837000: mbtoupr.obj's
  `_mbctoupper` (8370d0) is LIBCMT's last member, which `--compare` left out.

The build's bytes don't change; every gate passed.

`link7.py --compare` (878f4f3b0's tree, before / after):
- LIBCMT: 218 of 216, 195 in order / 215 of 215, 210 in order (214 with lib2's D3DX pull request, #3843, whose early
  shader members no longer ask for `__stricmp` and the rest ahead of the game's names); LIBCPMT 1 of 3 / 4 of 4;
- all library members' code: 401 of 408, 361 in order / 401 of 408, 380 in order (396 of 402 with #3843);
- names joined by weak externals: 44 / 44 (`__alldiv` is no longer joined; `_chdir` is a new row of FileMgr's).

**Learned:** LINK walks a library for the names unresolved in the order they were first referenced, objects in
command-line order, each in its symbol table's order (which is cl's first use), and OLDNAMES after LIBCMT; a default
library comes in the order the first objects' `/DEFAULTLIB`s name them
([symptom](../symptoms/2026-11-22-2106-libcmts-pull-order-says-which-crt-names-the-game-spelled-the-old-way-and-that-libcpmt-came-first.md)).

**Decided:** `<clocale>`, as the one C++ header that's only LOCALE.H, and still says which one isn't known. `stricmp` only
in the objects before the original's first direct reference: VehicleModelInfo.cpp's SetAnimFile comes before
AddVehicleRemapTxd's `isdigit` in the original too, so it can't be that reference and is `stricmp` as well; the
files after it give the same order either way and keep `_stricmp`.

**Next:** LIBCMT's one left: `stricmp.obj` comes after `memmove.obj` (UserTracks.cpp asks for `_memmove` ahead of
`__stricmp`), where the original has it before, so an object between VehicleModelInfo.cpp and UserTracks.cpp called
`_stricmp` that ours doesn't, or UserTracks.cpp's functions come in another order. rwcore's `bapipe`/`baerr`: the RW
3.6 SDK's baclump.obj asks for `_rxPipelineGlobalsOffset`, `RwResourcesFreeResEntry`, `_rwPluginRegistryInitObject`,
`RwErrorSet`, `_rwPluginRegistryGetSize`, `RwCameraStreamGetSize` in that order (AtomicDefaultRenderCallBack first),
ours in its own definition order (RpAtomicCreate first), which is #3750's kind for RenderWare.
