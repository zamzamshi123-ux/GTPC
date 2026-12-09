# 2026-11-10: CPedAttractor's ComputeDeltaPos and ComputeDeltaHeading, PedAttractor.cpp's copies

**Done:** 2 inline copies on #23's list match, compiled from files that already emit them, with no source change:

- 5e9640: `?ComputeDeltaHeading@CPedAttractor@@IBEMXZ`, from PedAttractor.cpp
- 5e9600: `?ComputeDeltaPos@CPedAttractor@@IBEMXZ`, from PedAttractor.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

