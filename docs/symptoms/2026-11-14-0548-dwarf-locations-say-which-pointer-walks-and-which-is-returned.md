# libGTASA's location lists say which of two pointers walks a buffer and which one is returned

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: locals

**Symptom:** a RenderWare draft copies into a buffer through one pointer and returns the other (`base = p; ... p[i] =
...; p += n; return base;`), and VC6 keeps the start in a register and the walker in memory where the original has it
the other way round, or a value the original keeps in a slot of its own is copied once where the original copies it
twice. Android's text, which matches on armv7, can have the roles swapped: clang gives the same code either way.

**Try:** read the locals' DWARF location lists and the rows of the add that steps the walker (`llvm-dwarfdump --name=<fn>
-c` on libGTASA.so; `tools/lines.py --cols`): the variable whose register is incremented is the walker, and the row's
column (`baseString += bytesToRead` at 20, not `nativeString +=` at 22) confirms its name. _rwStringStreamFindAndRead
(80a510) matched with baseString walking and nativeString returned, plus the `const RwBool valid` local the DWARF lists
for its version test. In the same way nScale's location at the start of ImageResampleGetSpan and GetAvgPixel is nArea's
register: each one-row arm makes its own scale (`nScale = RwFixedToReal(end - start);`), which matched both (80ca20,
80c600), with rwplcore.h's RwFixedToReal/RwFixedToInt for Android's guessed macros.
