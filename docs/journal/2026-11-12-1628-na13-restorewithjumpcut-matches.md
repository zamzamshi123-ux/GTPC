# 2026-11-12: RestoreWithJumpCut matches (na13)

**Done:** `CCamera::RestoreWithJumpCut` (50bab0, Camera.cpp, #26) matches. It was 85 bytes off in its cooperative
two-player arms. The original has a full copy of the RegisterReference tail in all four arms with the same registers in
each, which is the shape of one block allocated once and copied afterwards, so the call goes once after the arms. Written
so with Android's single `pTargetEntity =` after the inner `if`/`else`, cl cross-jumps the separate-cars arm into it; with
the pointer assigned in both inner arms, as the binary itself has it (a `mov ecx, [eax + 58Ch]; mov [edi], ecx` in each),
it matches. No FAKEMATCH: four parallel arms that each set the mode and the target is the plain way to write it, and the
binary's own four copies are the evidence; Android's form is where it differs.

**Left:** `CCam::Process_DW_PlaneCam1` (51c760, 68 bytes): the second line-of-sight test's pushes and the
`CWorld::pIgnoreEntity` store are interleaved with the wave's `src +=` earlier in the original. Brackets round the
wave's product, the product as a local or folded into the call, and the declarations moved ahead changed nothing;
moving the store or bracketing the pitch's scalars is far worse. Its comment lists them.

**Learned:** docs/symptoms/2026-11-12-1628.

**Picked (na13's six, by measuring every draft outside Control/Vehicles/Objects, Peds/Task/Interiors/Event,
FrontEnd/Renderer/Pipes, Audio, Collision and the RenderWare driver):** Process_DW_PlaneCam1 (68), CRope::Update
(557530, 70), RestoreWithJumpCut (85), CRenderer::ScanWorld (554fe0, 147), CGenericGameStorage::GenericSave (5d13e0,
200) and Resolutions (745920, 222). InitApplication (37) was claimed by zsrv's tiny5, and DoTankDoomAiming and
ApplyFriction are zsrv's.
