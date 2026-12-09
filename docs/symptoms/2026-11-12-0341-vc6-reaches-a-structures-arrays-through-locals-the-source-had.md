# VC6 reaches a structure's arrays through locals the source had, and reads a stored float's bits only through an RwInt32

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: locals

**Symptom 1:** a RenderWare draft is the original's code but much bigger (0x150 to 0x185 bytes). The original works
out `&camera->frustumCorners[0]` and `&camera->frustumPlanes[0]` once at the top (`lea edi, [edx + 0x124]`,
`lea esi, [edx + 0x94]`) and reaches every corner and plane from those registers. VC6 adds the offset to the camera
at each access, and the frame and registers then differ all through. Seen in `CameraBuildParallelClipPlanes` (7eede0)
and `CameraBuildPerspClipPlanes` (7ee740, bacamera.c).

**Try:** pointer locals initialised where they're declared, `RwV3d *frustumVerts = camera->frustumCorners;` and
`RwFrustumPlane *frustumPlanes = camera->frustumPlanes;`, used for every access, including the ones after a call
that takes the array. The parallel function needed both: 0x47c bytes with only the planes' local and 0x4eb with only
the corners'. For the perspective function's loop over the near and far corners, the original's induction pointer is
the far corner's z (`lea ecx, [edi + 0x38]`, then `[ecx - 0x38]` for the near corner). A `RwV3d *farCorner =
&frustumCorners[i + 4];` in the loop body gives that, where `frustumCorners[i + 4]` written out bases it on the near
corner.

**Symptom 2:** a sign test written with the RwSplitBits union, `((const RwSplitBits *)&v.x)->nInt >> 31`, reloads a
float the code has just stored (`mov [esi + 0x40], ecx` / `mov ecx, [esi + 0x40]`), where the original uses the
register it stored from.

**Try:** `*(const RwInt32 *)&v.x >> 31`. With it, `rwFrustumPlaneSetClosest` after `_rwV3dNormalizeMacro` uses the
stored register, and `CameraBuildParallelClipPlanes` matched.

**Symptom 3:** an unsigned inner-loop count tested with `jbe` where the original has `je` (the reverse of
[2026-11-12-0254](2026-11-12-0254-vc6-small-forms-that-matched-renderware-drafts.md)'s first item). **Try:**
`n != 0`. With the scan pointer starting one element ahead and moved at the end of the body, `_rxSelectionSort`
(810630, p2resort.c) matched (FAKEMATCH #1920, as Android cites DWARF for its `n > 0`).
