# Under VC6, RenderWare's epilogues follow where the source returns

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: flow

**Symptom:** a RenderWare draft (built with VC6 since #1832) differs only in its returns: the original reloads an
argument in one shared epilogue where VC6 gives a path its own (or the other way round), turns `i != 3 ? e : NULL` into
`neg`/`sbb`/`and`, or puts the copy out of line where the original puts the failure out of line. The old notes blamed the
9044 compiler for these, but VC6 is that compiler: the source returns somewhere else.

**Try:** move the returns, keeping Android's text otherwise. Each of these matched under VC6 (#1832, nrw4):
- a callback loop returning its object from inside the loop where Android breaks (`RpWorldForAllClumps`,
  `RpAtomicForAllWorldSectors`, `RpLightForAllWorldSectors`);
- dropping an early `return object;` that sits just before the function's own (`_rpD3D9LightDestructor`);
- a `default:` that sets the result to NULL and breaks instead of returning NULL (`RwMatrixTransform`, as
  `RwMatrixTranslate` above it is written);
- `if (anim) return _rpUVAnimInit(...); return NULL;` round an inlined callee (`RpUVAnimCreate`);
- a loop that breaks and a test after it, `if (i != 3) return e;` for the first loop and
  `if (i == 3) e = NULL; return e;` for the second (`_rpTriStripEdgeFindNext`);
- a failed last check clearing the flag that one final test reads, not returning itself (`RwTexDictionaryStreamWrite`);
- the copy inside a positive test, the failure after it (`RpMaterialClone`);
- a ternary store instead of an if/else (`RwIm3DSetTransformPipeline`).

- nested positive tests with one `return NULL;` at the end, `if (buildMesh) { ... if (newMesh) { geometry->mesh =
  newMesh; return geometry; } _rpBuildMeshDestroy(buildMesh); } return NULL;` inside `if (!geometry->mesh)`, give
  `RpGeometryUnlock`'s (74c800) shared NULL epilogue that both failures jump to; Android's early `return NULL` for the
  build mesh got one of its own (still a draft for its registers, nrw5).
