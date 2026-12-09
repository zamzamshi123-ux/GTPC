# 2026-11-30: x64 class C, string lengths and container sizes kept in 32 bits (#4471)

**Done:** the 64-to-32 bit narrowings of `modern.py --x64` that come from a `strlen`, an `fread`/`fwrite` count or a
`std::vector`'s `size()` (55 places -> 0), each written out with an explicit cast to the type it is stored in:

- **CPedAttractor**: the 24 `size()`s of its ped, task and attractor vectors (a handful of peds each).
- **Bugstar**: the 13 field lengths passed to SetField and AddCustomFieldData.
- **CFileMgr**: `fread`/`fwrite`'s counts returned as `int32` (Read, Write and LoadFile's 16 KB reads).
- `strlen` of names, labels and file names in cheat.cpp, pickups.cpp, script12.cpp, FileLoader.cpp,
  FileLoader_overlay.cpp, Pad.cpp, fxLoad.cpp, VehicleModelInfo.cpp, NodeNamePlugin.cpp, messages.cpp,
  handlingMgr.cpp and skeleton.cpp.

None of them can reach 2 GB: they are names, text lines, files the game reads in 16 KB pieces, and lists of peds.

**Learned:** the casts leave cl 13's output alone (the same types to cl 13): both exes are byte-identical and the count
windows unchanged.
