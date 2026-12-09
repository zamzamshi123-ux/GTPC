# Scratch registers one turn behind from a call's argument on are an inline getter where the original read the member

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: registers

**Symptom:** an otherwise exact function has `eax`, `ecx`, `edx` one turn off over a stretch: the two `&posn`
arguments of a call are `lea eax` / `lea ecx` for the original's `lea ecx` / `lea edx`, the next address `edx` for
`eax`, and every scratch load after it follows, until a call's result holds `eax` and the turn falls back in step.
`CCam::Process_1rstPersonPedOnPC` (50eb70), 33 bytes after its other difference was gone. No local, declaration order,
initialiser form or statement order moved it (some thirty variants over three passes).

**Try:** look at the first argument load ahead of the stretch that is the same instruction in both, and whether it's
written through an inline getter. Here it was `GetAnimHierarchyFromSkinClump((RpClump *)CamTargetEntity->GetRwObject())`:
with the member read directly, `(RpClump *)CamTargetEntity->m_pRwObject`, as Android's Camera.cpp itself writes
the same call for its pHandyCopPointer, the function matched. The load is `mov eax, [eax + 18h]` either way.

Measured by taking statements out (try-func's diff, ours on the left): cl hands the three registers out in turn,
skipping one that's busy, and takes them in the order it generates the code, not the order the scheduler leaves. With
the getter, the object's load takes its turn *ahead of* the three loads of the vector copy written before the call
(`CVector posn = vecHeadCamOffset;`): with no copy the `lea`s are `edx eax ecx`, with one member copied `eax ecx edx`,
with two `edx eax ecx`, with neither copy nor argument `ecx edx eax`. The direct read wasn't taken apart the same way: that its load takes
its turn after the copy's, one turn more by the time the `lea`s come, is what the matching bytes imply. So the tell is a turn that's off from a call's arguments on
with nothing different ahead of it, and the fix is in how the argument itself is read, not in what's declared.
