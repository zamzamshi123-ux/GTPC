# A bare `ret` after a file's last function can be a destructor that inlines a function defined below it

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.

Family: calls

**Symptom:** an unreferenced `ret` sits right after the last function of a file (71d7a0, after mblur.cpp's code,
filed under occlusion.cpp), not in the run of copies before the file's code.

**Try:** look for an inline destructor or accessor that calls a function the file defines later. Android's
`~CMBlur() { MotionBlurClose(); }` compiles to a bare `ret` (MotionBlurClose does nothing on PC), and cl defers the
copy to after the file's last function because it inlines the later definition: `??1CMBlur@@QAE@XZ` lands exactly in
the binary's slot. Related: pool sizes come from body-less statics the DWARF lists (`CIplStore::GetSize` = 256 at
404320, `CColStore::GetSize` = 255 at 410300, `mov eax, imm; ret`), used by each store's `Shutdown` loop.
