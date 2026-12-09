# A copy between two files' code belongs to the file after it

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.

Family: tools

**Symptom:** a still-asm copy of an inline (no references, 16 or 32 bytes) sits between the last non-inline function of
one file and the first of the next, so its `.text` neighbours don't say whose it is, and config/functions.csv's `unit`
is often a third file (fx.cpp's 4a1340-4a13a0 were filed under fx.cpp, after `Fx_c::Exit`, before fxEmitter.cpp's
`RenderBegin`).

**Try:** give it to the following file. cl puts an object's out-of-line inline copies (COMDAT selection "any") ahead of
its own functions (selection "no duplicates"): Placeable.obj, clouds.obj and Game.obj all open with their copies. Over
the matched copies that sit in such a gap, 2,264 are the following file's and 43 the preceding one's, and those 43 are
scalar deleting destructors, destructors and constructors a vtable emits at the end of the object (`??_GCBuilding` at
404130, AudioEngine.cpp's audio entity constructors at 507450-5074d0). A copy inside one file's run is that file's
(2,351 to 28). To tell the two kinds of matched function apart, read the selection byte of the COMDAT section's aux
symbol in the matched source's object (1 is a definition, 2 an inline copy; statics are definitions too).
