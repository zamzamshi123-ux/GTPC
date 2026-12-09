# An unused file static of a class emits its constructor's copy, and moves the file's guard names by two

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-15.

Family: calls

**Symptom:** an unreferenced copy of a constructor (`mov eax, ecx; mov dword ptr [eax + 328h], 0; ret` at 411e10, or a
bare `mov eax, ecx; ret` at 574330) at the edge of a file's inline copies, in a file whose code never constructs that
class, and no dynamic initialiser for it in the file's `_$E` list.

**Try:** look in libGTASA's DWARF for a file-scope variable of a class type with no `DW_AT_location` (an unused static,
`_ZL...` linkage name) or a global Android's text defines. Collision.cpp has `static CLoopTimer loopTimer;` (line 85; the
class is at line 51, its constructor `num = 0`), which Android's text leaves out. Defining it emits
`??0CLoopTimer@@QAE@XZ` at 411e10 and no initialiser: cl 13 inlines the constructor into the initialiser and then deletes
the initialiser, as nothing reads the object. Frontend.cpp's `CMousePointerStateHelper MousePointerStateHelper;`
(Android's Frontend.cpp:46, ahead of FrontEndMenuManager as in the original's .bss) emits the empty constructor's copy at
574330 the same way.

**Cost:** the deleted initialiser still takes two `_$E` numbers, so every function static's guard after it (`?$S15@...`)
gets a name two higher. The guards have no name in the exe, so add the new names as alias rows next to the old ones in
`config/aliases/<unit>.csv` (the link fails with `undefined reference to ..._?$S20@...` until you do).
