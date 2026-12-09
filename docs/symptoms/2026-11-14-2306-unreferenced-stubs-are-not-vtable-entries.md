# The asm-only `ret` stubs are referenced by nothing, so no vtable slot names them

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.

Family: classes

**Symptom:** a bare `ret`, `ret N`, `xor eax, eax; ret` or `mov eax, ecx; ret` that is still in asm looks like an empty
virtual. But a raw scan of gta_sa_compact.exe (every 4-byte absolute value in every section, plus every E8/E9 rel32 in
.text) finds no reference to 123 of the 127 remaining game stubs and accessors. Only 421120, 5eccb0, 6e52d0 and 7467d0
have call sites, and 59b890's one hit is the bytes of `nop; mov eax, 59h`. The linker didn't fold identical functions:
82 distinct `xor eax, eax; ret` bodies and 37 distinct bare `ret` bodies are each a vtable target in .rdata. So an empty
virtual's copy is always referenced through its vtable, and an unreferenced copy is something else: an out-of-line
empty function that nothing calls, or a copy cl emits even though every use inlined (implicit or empty
constructors/destructors of the file's globals).

**Try:** don't look for vtable slots. Name the copy from what its emitter object compiles. First, align the object's
function order with the binary's (helpers/nunt4/align.py): 44cf80 was `??0CPathFind@@QAE@XZ`, which pathfind.obj already
emitted. Second, use libGTASA's symbol order and line numbers (`llvm-nm -n -S` + `llvm-symbolizer`) for that .cpp's empty
out-of-line functions. Camera.cpp's 509a10/509a20 are `~CIdleCam` (the copy that `CIdleCam gIdleCam;`'s atexit thunk
inlines) and Android's empty `CheckValidCam()`, which libGTASA defines right after `gIdleCam`. A definition that needs no
new declaration, placed after Camera.cpp's count-fragile functions (here, right after `gIdleCam`), leaves all three of
them matching.
