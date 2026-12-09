# 2026-11-23: #3863 (vs02) src/Game/Renderer/Occlusion.h and occlusion.h: one header, occlusion.h

**Done:**
- **The clash**: `src/Game/Renderer/Occlusion.h` was a 10-line partial (`COcclusion` with only `IsPositionOccluded`,
  "declarations are added as decompiled units need them"), and `occlusion.h` the full header (COccluder,
  COcclusionLine, CActiveOccluder, COcclusion's statics and functions), which occlusion.cpp, Renderer.cpp,
  Init_overlay.cpp and FileLoader_overlay.cpp include. Only `src/Game/Vehicles/cargen.cpp` included `Occlusion.h`.
  On a case-insensitive checkout (Windows, macOS's default) git writes one of the two into the same file, so
  cargen.cpp would get whichever came last.
- **Settled as `occlusion.h`**, by the evidence: Android's tree has only `src/Code/Renderer/occlusion.h`, and its
  cargen.cpp includes `../Renderer/occlusion.h`; libGTASA's DWARF names the file `occlusion.h` (its `AddOne(CMatrix)`
  declaration is at `occlusion.h:127`, as our header's comment says); it's the header of `occlusion.cpp`, also
  lowercase. cargen.cpp now includes `../Renderer/occlusion.h` and the partial is removed.
- `git ls-files | sort -f | uniq -di` finds no other case-only clash, and none between folder names either
  (`git ls-files | sed 's|/[^/]*$||' | sort -u | sort -f | uniq -di`).
- `tools/gen-ide.py` run again: the projects in `ide/` lose `Occlusion.h`.

**Count:** cargen.cpp isn't a count-fragile unit, and its functions don't move with the bigger header (`try-func.py
src/Game/Vehicles/cargen.cpp`: 0 failed). `count-windows.py --reads Renderer/occlusion.h` lists only Init_overlay.cpp,
whose include didn't change; no fragile unit reads cargen.cpp's includes differently, so nothing was paid. All seven
gates and `gen-ide.py --check` pass.

**Learned:** count-windows.py's `--reads` already resolves includes case-insensitively (as Windows would), so it
reported the same unit for both spellings.
