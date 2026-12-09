# 2026-11-11: RenderWare is built with VC6 SP5 and the Processor Pack

**Done**
- Found the compiler behind the SDK objects' `@comp.id` 48/49 build 9044: VC6 SP5's `cl` 12.00.8804 with the Processor
  Pack's `C2.DLL` 13.00.9044. A test compile with it is stamped 48/9044 as C and 49/9044 as C++, and `rwplcore.h` defines
  `RW_MSC_VER` as 1200. Every RenderWare draft's object in the SDK is stamped that way; the cl 13 pre-release (9178)
  objects are only SSE math helpers.
- `tools/build.py` compiles `src/RenderWare/` with it, from `deps/vc6/BIN`, at `/O2 /Gy /GX /MT /G5 /Ob2`. The files in
  `config/renderware-cl13.txt` stay on cl 13 at `/O2 /G5 /d2inlS100`. `tools/fetch-deps.sh` and `tools/extract-deps.sh`
  take its five files from Microsoft's media on archive.org: `MSPDB60.DLL` from the Visual C++ 6.0 Professional disc
  (X04-58170, an `.mdf` that `tools/mdf-to-iso.py` turns into an `.iso`), `CL.EXE`, `C1.DLL` and `C1XX.DLL` from SP5, and
  `C2.DLL` from the Processor Pack. They're the same bytes as github.com/nolffan/toolchains' `msvc-6.00-9044/BIN`. The deps
  zip has them.
- Nine string literals have another name under VC6 (a four-letter hash where cl 13 has eight), so their aliases have a row
  for each name.

**Learned**
- Nearly all of the game's RenderWare is the SDK's objects unchanged: of 1,678 functions found by name in both, 1,618 are the
  same bytes with relocations masked. The 60 that differ are in 11 objects, most of them in `d3d9raster.obj` (45 of 49).
- With no source changed, VC6 gives 1,075 of the 1,098 RenderWare functions that matched with cl 13, and 145 of the 428
  drafts. `/Ob2` is what cl 13's `/d2inlS100` stood in for: without it VC6 gives 967 and 93. `/Ox` and plain `/O2` give the
  same as `/O2 /G5`, and `/G6` is far worse (420 and 4).
- What VC6 loses is code written for cl 13: static helpers it inlines into every caller and drops while the original keeps
  them (`_D3D9Raster24_32LinearSetFromImage`, `_SkinFindNumUsedBones`, `_WorldSectorStreamGetSizeActual` and nine more), a
  frame pointer the original keeps in the vertex shader files, and the rest.

**Decided**
- A RenderWare file stays on cl 13 only while some of its matching code loses under VC6, so the build still matches. The 15
  files are listed in `config/renderware-cl13.txt`.

**Next**
- Accept the drafts that match under VC6 as they are: 100 of the 145 at the time of writing are in files built with VC6.
- Rewrite the cl 13 files' code for VC6 and take them off the list, starting with those whose drafts VC6 matches
  (`rpmatfx.c`, `baclump.c`, `d3d9device.c`).
- Go through the rest of the RenderWare drafts with VC6: 118 are within 8 bytes, against 38 with cl 13.
