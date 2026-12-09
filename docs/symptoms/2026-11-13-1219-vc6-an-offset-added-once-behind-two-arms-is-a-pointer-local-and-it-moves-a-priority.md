# VC6: an offset added once behind two arms is a pointer in a local, and it moves an allocator priority

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** a RenderWare draft under VC6 is the original's instruction for instruction with two callee-saved registers
swapped through the whole function (ebx and ebp in `_rwSkinD3D9AtomicAllInOneNode`, 7c7b90: 78 instructions of 451, none
with registers masked). Where an `if`/`else` picks one of two pointers and both arms add the same offset
(`resEntryHeader = (RxD3D9ResEntryHeader *)(atomic->repEntry + 1);` against `geometry->repEntry + 1`), both have each
arm's load and one `add ebx, 18h` behind the arms, so the code doesn't show which was written.

**Try:** take the pointer in a local in each arm and add the offset once after them
(`repEntry = atomic->repEntry; ... resEntryHeader = (RxD3D9ResEntryHeader *)(repEntry + 1);`). VC6 merges the two adds
either way, but written in each arm the header has two definitions, and the allocator's log
(`tools/logging-cl.py --vc6 ... /d2Fgout.log`) had it at priority 142 against the stride's 138: the header was coloured
first, found ebx carrying 200 (a range kept for it) and took ebp, leaving ebx to the stride. With one definition the
stride goes first and takes ebp, the header ebx, as the original has them. 7c7b90 matched with it; the same form in
`_rpD3D9SkinVertexShaderAtomicRender` (7c8060) gives the original's `lea ebp, [eax+18h]` and its store.
