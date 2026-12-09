# 2026-11-16: lib1, the import thunks made from the import table, and a survey of the other libraries (#2745)

**Done:** the 159 import thunks left asm/. `config/import-thunks.csv` has one row per thunk: its address, the label the
rest of the build calls it by, its kind, the DLL and the `__imp_` slot (both from the exe's import and delay-import
directories), and its slot's size and fill. `tools/thunks.py` writes them as Microsoft's linker does from an import
library, into `build/obj/import-thunks.obj`, one section per thunk named `.f<address>` as a placed function's is. The
script places each by `config/link.txt`'s order with its fill, as it places compiled code.

- 155 are `jmp dword ptr [__imp_<name>]`, kind `jmp`. Direct3DCreate9, CoUninitialize and recv are padded to their slots
  with `0CCh`.
- 4 are delay-load stubs, kind `delay`: `mov eax, offset __imp_<name>`, `jmp` to the DLL's tail, and the tail
  `push ecx; push edx; push eax; push offset <dll>_dll_import_table; call __delayLoadHelper2; pop edx; pop ecx;
  jmp eax`. Each of the four delay-loaded DLLs (d3d9, DINPUT8, DSOUND, DDRAW) has one import, so each stub has a tail
  of its own. `__delayLoadHelper2` is still in asm as `sub_820dbd`. The scan matched DELAYIMP.LIB's `delayhlp.obj` there.
- Left in asm: `DirectInput8Create` (817523). Its file is the thunk followed by 2.8 KB of dinput8.lib's data formats
  (`c_dfDIMouse` and the rest, in `.text`). That row would have to be split first. `sub_8180d0` and `sub_8180f0` were
  never thunks. They're QuickTime's `SysBeep` and `SndDoCommand` (qtmlClient.lib's `SoundShim.obj`, byte for byte), so
  `functions.csv` and `gen-units.py`'s ranges now put them under `Libraries/QuickTime`.
- `report.py --summary` counts the thunks as imported, and so complete. They're in `Libraries/`, which the figures leave
  out, so progress doesn't change.

**Learned (the survey):** `scan.py` (in lib1's scratch folder) takes every code section of a `.lib`'s members, masks its
relocations, and looks for it in the compact exe's code. A function counts as found when it starts inside a section
that matched in full. Sections under 8 bytes are skipped.

| Unit | Library | On disk | Found |
|---|---|---|---|
| C runtime (743) | VS.NET 2002's LIBCMT.LIB (cl 13.00.9466, /MT), plus LIBCPMT.LIB and DELAYIMP.LIB | `deps/vc7/LIB` | 644: LIBCMT 629, DELAYIMP 12, LIBCPMT 3 |
| D3DX (1,362) | DirectX 9.0b's d3dx9.lib (static, before d3dx9_*.dll) | `deps/dx90bsdk/sdk/Lib/d3dx9.lib` | 1,053 |
| QuickTime (239 + 2) | QuickTime 6 SDK's qtmlClient.lib | `deps/qt6sdk/.../Libraries/qtmlClient.lib` | 238 of 241 |
| libpng and zlib (341) | libpng 1.0.12 (June 8, 2001) and zlib 1.1.3, by their .rdata strings; RenderWare 3.6's rtpng.lib has both | `deps/rw36/.../lib/d3d9/release/rtpng.lib` | 324 |
| libjpeg (242) | IJG libjpeg 6b (`JPEG_LIB_VERSION` 62, `jpeg_compress_struct` 0x168 bytes), cdecl, sitting among the game's objects | nothing: not in d3dx9.lib (its copy is in namespace D3DX, `__stdcall`) | 1 |
| HASP (77) | Aladdin's HASP4 API object (`hasp()`, HASPUT16.DLL, HASPDOSDRV) | nothing | 0 |
| Import thunks (162) | the linker's own, from the import table | config/import-thunks.csv | 159 imported |

DirectX 9.0b's d3dx9.lib has its own zlib 1.1.4 and libpng 1.0.5. Those aren't the exe's: the exe's are 1.1.3 and
1.0.12, which is rtpng.lib's. Most of what wasn't found is under 8 bytes, which the scan skips: D3DX's CPU dispatch
`init_*` stubs and its empty constructors, and the CRT's small helpers around 820d0a and 82134f. These need a look at
the section level.

**Decided:** the design for a library linked from its object.

- The `.lib` member is taken out of the user's own library file in `deps/` by build.py's own archive reader. Nothing
  else is needed: ld places a member's sections by name, as it places asm/'s.
- A row per object section gives the library, the member, the section and the address. It lives in a config file of
  its own like `import-thunks.csv`, not in `config/matched/`, so that `try-func.py --all` and the name checks don't take
  it for compiled code. `asm_files` leaves those addresses out, and `script_lines` places the section with its fill.
- Without /Gy, a library object's `.text` holds several of `functions.csv`'s rows, so it takes the first row's slot and
  the rows after it.
- What the objects reference of their own data (their statics' `.data`, `.rdata` and `.bss`) is still in asm/data. It
  has to be either placed from the object too, which needs the asm data files split at the object's boundaries, or have
  each static externalised to the asm's label, as `ready_object` does for a compiled file's statics. That's the real work
  for the CRT and D3DX.
- Every library stays out of the figures, by unit.

**Next:** the order to take the rest in, from what's on disk:

- QuickTime, from qtmlClient.lib.
- libpng and zlib, from rtpng.lib. That needs the maintainer to say whether rtpng.lib may be linked: the RW36 libs are
  reference only, but what this part of it holds is libpng and zlib, not RenderWare.
- The CRT and DELAYIMP, from VS.NET 2002's libraries.
- D3DX, from d3dx9.lib.
- libjpeg 6b's source and HASP4's object aren't on disk, and the user would have to supply them.
