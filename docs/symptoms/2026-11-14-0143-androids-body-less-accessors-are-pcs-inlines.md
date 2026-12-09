# Accessors Android declares with no body can be PC inlines whose copies are still in asm

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.

Family: calls

**Symptom:** a run of one-line `this`-based getters (`lea eax, [ecx + N] / ret`) sits in a file's run of copies. Nothing
calls them, the file's compile doesn't list them, and N is a member that the file's code (and Android's source) reads
directly. Android's class declares an accessor for each of those members with no body: `CCamera::GetLeftFrustumNormal()
const;`, `GetFrustumWorldNormals() const;` and so on (Camera.h:846-858). Its decompiled source reads the members, because
clang inlined the accessors.

**Try:** give each accessor its body, inline in the class, and have the code that reads the member call it.
`CCamera::IsSphereVisible`, through `GetInverseMatrix`/`GetMirrorInverseMatrix` and the four `Get*FrustumNormal`, gives
carctrl.cpp's 420be0-420c30. `CEntity::GetIsBoundingBoxOnScreen`, through `GetFrustumWorldNormals(_Mirror)` and
`GetFrustumPlaneOffsets(_Mirror)`, gives Entity.cpp's 532860-532890. Every inlined caller stays the same. The new
declarations in Camera.h do flip padded functions, though (ProcessArrestCamOne, Process_DW_HeliChaseCam, Stats, PedGroup).
