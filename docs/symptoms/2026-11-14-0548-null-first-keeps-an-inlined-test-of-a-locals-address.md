# `NULL != p` keeps VC6's test of an inlined pointer parameter that is a local's address

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.

Family: flow

**Symptom:** a RenderWare draft has the SDK object's code but for a test the original keeps and VC6 folds away: an
inlined helper (or an inlined function's result) tests a pointer that is the caller's `&local`, and the original still
has `lea eax, [esp + N]; test eax, eax; je/jne` there, which pins the local to a stack slot of its own and moves the
frame, registers and inliner verdicts after it. `if (p)`, `if (!p)`, `p != NULL`, `== NULL`, braces, nesting, result
locals and pointer locals all fold it.

**Try:** write the comparison with NULL first: `if (NULL != p)` / `status = (NULL != Helper(&local));`. With NULL as
`((void *)0)` VC6 doesn't fold that form against an address constant (scratch-tested: only this spelling keeps the
`lea; test`). Matched this way: MatFXMaterialCopy (810d20, `NULL != baseTransform` in the inlined
RpMatFXMaterialGetUVTransformMatrices), RpSkinCreate (7c75b0, `(NULL != usedBoneList) && numUsedBones` in the inlined
SkinCreateSkinData) and RpClumpStreamRead (74b420, `status = (NULL != GeometryListStreamRead(stream, &gl));`, which
libGTASA's columns give for the frame list read too: the call at column 27). The extra comparisons also add 2 each to
VC6's inliner size, which can settle a budget (74b420's first GeometryListDeinitialize). The game's own code (cl 13)
wasn't tried.
