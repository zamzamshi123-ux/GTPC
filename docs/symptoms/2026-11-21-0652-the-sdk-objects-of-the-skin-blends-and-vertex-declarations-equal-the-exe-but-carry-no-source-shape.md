# The SDK objects of the skin blends and the vertex declarations equal the exe, but carry no source shape

Family: tools

**Symptom:** a RenderWare D3D9 FAKEMATCH (#2668 #2715 #2762 #2799 #3024) needs a hint at the original's text, and the
SDK in `deps/rw36` ships the objects.

**Measured** (crQ, 2026-11-21): `rpskin.lib`'s `plugin/skin2/obj/d3d9r/skind3d9generic.obj` and `rpworld.lib`'s
`world/obj/d3d9r/d3d9vertexdeclaration.obj`, pulled from the archives and compared function by function with the exe,
with each object's relocation fields masked. All 25 functions are byte-identical: the four blends, the two transposes,
the two PrepareMatrix functions, and every `_rpD3D9VertexDeclaration*`, `_rpD3D9GetMinMaxValues*` and
`_rpD3D9FindFormat*`. They hold nothing about the source's shape:

- `.debug$S` is 0x80 bytes, just the object's path and `@comp.id` 0x00302354 (compiler 48, build 9044). There are no
  line numbers, types, locals or macro records.
- `.debug$F` has one FPO record per function. These give the locals' dwords (7 in GenericMatrixBlend and Blend2Weights,
  0 in the one-bone blends, 0x21 in PrepareMatrixTransposed), the parameter dwords and the saved registers, which the
  compiled bytes already fix.
- The four blends have no relocations at all. Everything they read comes through their parameters, so a relocation can't
  show a macro, a temporary or a pointer type.
- skind3d9generic.obj defines an unreferenced file static `_One` in `.rdata`, holding `0x3f800000` (1.0f). VC6 keeps
  an unreferenced static const. It also folds `*(const RwInt32 *)&One` to the immediate, so `WEIGHTBITS(w) >=
  WEIGHTBITS(One)` and `>= 0x3f800000` compile to the same `cmp [ecx], 3f800000h`. The file had a `One`, but whether the
  weight tests used it can't be read off the object. The 4 bytes' place in the exe is the data-placement work's
  (#2746), not this one's.

**Try:** for these files, read the object only for what the code already shows (registers, frame, order). Get the
source shape from VC6's own logs (`commute`, `sched`, the colour log) instead. A `static const` the object defines and
never references is still a definition the source had.
