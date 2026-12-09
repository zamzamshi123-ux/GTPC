# An argument loaded into eax and taken with lea is the 9044 compiler's

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: registers

**Symptom:** a RenderWare function loads an argument into one register and takes the value it keeps with a `lea`
into another, the first register dying straight away: `mov eax, [esp + 4]` / `lea ecx, [eax + 94h]` in
`RwCameraFrustumTestSphere` (`7ee2d0`), `mov eax, [esp + 4]` / `lea ecx, [eax + 3]` in `StalacTiteAlloc` (`805890`).
cl 13 loads the argument straight into the register the value lives in and adds to it there (`mov ecx, [esp + 4]` /
`add ecx, 94h`), 2 or 3 bytes off, and the 9044 compiler's own `mov` of the argument often sits elsewhere too.

**How common:** a scan of the original's code for the original's form (`mov r1, [esp + n]`, then within five
instructions `lea r2, [r1 + k]`, with `r1` written or clobbered before it's read again) finds it 44 times in 27
RenderWare drafts and in none of the 1,092 matching RenderWare functions. In the game's own matched code, which cl
compiled, it's there twice (`CTheScripts::Load`, `CGroupEventHandler::ComputeResponseNewGangMember`), and both are an
expression's temporary, pushed or stored at once, not a variable that's then kept. Where the 9044 compiler's
`mov` lands in the register the value lives in, it adds in place, as cl does: 26 times in the matching RenderWare code
(`_rwFrameSetStaticPluginsSize`'s `mov eax` / `add eax, 3`, `_rwResHeapFree`'s `add eax, -20h`). `rxD3D9SubmitNode`
has both in a row: `mov ecx, [esp + 20h]` / `lea eax, [ecx + 8]`, then `mov ecx, [esp + 18h]` / `add ecx, 8`. So that
compiler puts the argument's load in the first free register and the variable in its own, joined by a `lea` when they
differ; cl targets the load at the variable's register.

**Drafts with it:** `GeometryListInitialize`, `RpWorldSectorForAllAtomics`, `RpWorldSectorForAllCollisionAtomics`,
`RtBMPImageRead`, `RwCameraFrustumTestSphere`, `RwD3D9CameraIsBBoxFullyInsideFrustum`, `StalacTiteAlloc`,
`StalacMiteAlloc`, `TriStripBinEntryArrayCreate`, `_rpD3D9SkinVertexShaderMatrixUpdate`, the five
`_rpD3D9VertexDeclarationInst*` (V2d, V3d, V3dComp, V3dMorph, Weights), `_rpGeometryNativeRead`/`Write`,
`_rpWorldSectorNativeRead`/`Write`, `_rpMeshRead`, `_rpTriStripEdgeFindNext`, `_rpUVAnimCreateConsistantMatrices`,
`_rwD3D9Im2DRenderPrimitive`, `_rwD3D9Im2DRenderIndexedPrimitive`, `_rwResHeapAlloc`, `_rwResHeapRealloc`,
`rxD3D9SubmitNode`.

**Tried, none changed cl's `mov ecx` / `add`:** compiled as small test files with the RenderWare flags, a
`RwCameraFrustumTestSphere` and a `StalacTiteAlloc` of the same shape, each written as:

- a local for the planes pointer or the rounded size; a local copy of the argument (also with a second, unused copy of
  the other argument); the pointer held in a `const` local (`const RwFrustumPlane *const base`) and copied;
- `&camera->frustumPlanes[0]`; `camera->frustumPlanes + numPlanes - 6`; a cast of the camera to non-`const`;
  `(const RwFrustumPlane *)((const RwUInt8 *)camera + 0x94)`; the argument as `const void *` or `RwInt32` cast inside;
- a getter macro (`#define GETP(c) ((c)->frustumPlanes)`), a `static __inline` getter, a `__forceinline` rounding
  helper;
- the statements in other orders (count and result first, pointer last); a `for` with the pointer set in its header;
  an index loop over `camera->frustumPlanes[i]` (cl strength-reduces it to the same pointer); an end pointer;
  the loop in an inner block;
- the argument `register`, `const`, `volatile`, read through `*(volatile RwUInt32 *)&size`, through a pointer to it,
  and with its address passed to a call (that one changes the whole function);
- `int` against `unsigned` for the size; the rounding as `s = size + 3; s &= ~3;`;
- the sphere copied to a local struct first;
- flags: `/G6`, `/G7`, `/GB`, `/Os`, `/Ox`, `/O1`, `/Oa`, `/Ow`, `/Op`, `/Ob0` (`/Oy-` adds a frame).

**Try:** nothing in the source. Leave these drafts with a comment pointing here, and don't spend tries on the `lea`:
work what else differs in them. A RenderWare draft whose first difference is this `mov`/`lea` and nothing else won't
match with cl 13.
