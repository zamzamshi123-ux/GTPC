# 2026-11-16: lib2, QuickTime linked from the QuickTime 6 SDK's qtmlClient.lib (#2745)

**Done:** all 241 of `Libraries/QuickTime`'s functions (8180d0-81e400) left asm/. They're linked from the user's own
`deps/qt6sdk/.../Libraries/qtmlClient.lib`, the first library done the way lib1's design says.

- `config/libraries.csv` names the library, its file under `deps/` and the file's sha256.
  `config/libraries/qtmlClient.csv` has a row per section placed: 705 sections of five members, `SoundShim.obj`,
  `ClientToolboxAPI.obj`, `MoviesWin32Glue.obj`, `FilesShim.obj` and `QTLoadLibraryUtils.obj` (Toolbox's copy of
  `SoundShim.obj`, not ComponentGlue's). Each row gives the address, the asm's label, the member, the section number, the
  library's name for it, the slot and its fill, all `0CCh`.
- `tools/libraries.py` reads the archive itself, so it needs no tool and works the same on Windows. At each link it takes
  the five members out into `build/obj/libraries/qtmlClient/` and names each placed section `.f<address>`, as a compiled
  function's is. Everything else in the member becomes `.unused`, its externals made local. `build.py` places the
  sections by `config/link.txt` with their fill, defines each asm label as `__placed_f<slot> + offset`, and leaves out
  every asm file that starts in a slot.
- All five members are built with /Gy, so every section is one function. The case of a member built without it (one
  `.text` for several functions) is handled by rows that name the same section: the first row takes the slot, and asm
  files that start inside it are left out. Nothing uses it yet.
- `report.py` counts them as imported (241 of 241), in `Libraries/`, so the figures don't change.

**Learned:**

- lib1's 3 "unmatched" functions match. 8194b0 and 8194c0 are `_callQTMLInitInternals` and `_callQTMLTermInternals`, a
  5-byte `jmp` each, which the scan skipped as under 8 bytes. 819500 is `__CallComponentFunctionWithStorage`, which has
  the same masked bytes as `__CallComponent` before it, and the scan put both at 8194e0. Nothing is left in asm.
- 464 of the 705 sections start inside a row of `functions.csv`: IDA took glue functions that nothing calls by a name
  for part of the function before them (`sub_818db0`, 192 bytes, is `_NewHandle` and the five after it). So the rows
  go by section, not by `functions.csv`'s rows ([symptom](../symptoms/2026-11-16-1022-a-library-section-can-start-inside-a-functions-csv-row.md)).
- Data stays the asm's, and it works as `ready_object` does it: each symbol the placed code reads outside its own
  sections is made an undefined one named after the asm's label at its address
  (`config/libraries/qtmlClient-references.csv`, 21 rows). That covers the four dispatch pointers of
  `ClientToolboxAPI.obj`'s `.data` (`_autoPatchThoseAddressesAddr` is `unk_8e2a08`), `_QTMLInstance`, the static
  `_QTMLusecount` (keyed by its member), 12 strings, and the CRT's `_strncpy`, `_getenv` and `__access`. A row with no
  member applies to every member, so `SoundShim.obj`'s undefined `_autoPatchThoseAddressesAddr` gets the same label
  as `ClientToolboxAPI.obj`'s definition. Imports (`__imp__GetProcAddress@8`) are left as they are, as asm/imports and
  the import libraries both use those names.
- `config/aliases/Game/Audio/AudioFileQT.csv`'s rows (`_NewHandle` = `sub_818db0`) now name a symbol the library object
  also defines. The script's assignment and the object agree on the address, and ld takes it without a complaint.
- The rows were made with a scan in this run's scratch folder (`gen_qt.py`). It searches each member's code sections in
  the member's order, each from where the one before it ended to one alignment further on, with relocations masked.
  Then it reads every relocation's target out of the exe to find the asm label there, and checks that the ones going to
  placed code agree with where that code was placed.

**Decided:**

- Where `deps/` has no qtmlClient.lib, or one with another sha256, the build stops and says which file, and that
  fetch-deps.sh, extract-deps.sh and package-deps.py's zip provide it. There's no fallback to asm, as the asm is gone.
  `package-deps.py` already packs `deps/qt6sdk/QT6 SDK (Win)` and `extract-deps.sh` unpacks the SDK's zip, so the CI
  pipelines have it.

**Next:** the CRT and DELAYIMP from VS.NET 2002's libraries, then D3DX. The data there is bigger and the asm's data
files will often hold an object's data whole, but references by label work the same way. A member built without /Gy
will first show up there.
