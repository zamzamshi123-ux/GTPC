# An inlined GetPosition() pointer below the exception state's priority takes ecx, and its load is copied into both arms

Family: locals

**Symptom:** an inlined `CPlaceable::GetPosition()` read (`vecOffset.z = pPed->GetPosition().z;`) comes out as `test ecx,
ecx; ...; je L; add ecx, 30h; mov ecx, [ecx + 8]; mov [slot], ecx; jmp J; L: lea ecx, [edx + 4]; mov ecx, [ecx + 8]; mov
[slot], ecx; jmp J`. The original selects the pointer into another register and loads once: `lea eax, [ecx + 30h];
jne M; lea eax, [edx + 4]; M: mov ecx, [eax + 8]`. With the pointer in the matrix pointer's own register the `lea` turns
into an `add`, which sets the flags. So it can't go ahead of the branch, and the short tail is copied into each arm. In
the colour log the pointer's `$T` node comes after a constant's pick that drops other ranges (`dropped ...` lines), and
there it has `prefer: ecx:1`. With a priority above that constant's, the same pointer has no preference.

**Try:** count its priority, `2 * n` for each of its three blocks (the two defs and the load, each with `n` ranges). On
CTaskUtilityLineUpPedWithCar::ProcessPed (6513a0) it's 12, one below the exception state's byte constant (tv0, prio 13,
`mov ebx, 4`). A probe `gIdaProbe++;` after the load (one range more in its block) gives 14. The pointer is then
coloured before the constant with no preference and takes eax, and the code is the original's but for the probe.
Without the probe, take the non-null address ahead of the test: `CVector *pPos = &pPed->m_pMat->GetTranslate(); if
(!pPed->m_pMat) pPos = &pPed->m_transform.GetTranslate();`. That puts the def in the test block with the code before
it, the pointer's prio goes to 16, and the bytes are the original's. A second pointer in the same function (the water
block's, prio 9 -> 13) took the same form. There it cost one instruction: the explicit `!m_pMat` test lets cl store a
nearby GetRight()'s 0.0f z as `mov [slot], eax` (eax is the matrix pointer, known 0 on that path) where the original
stores an immediate. Seven spellings of the test didn't change that. Both forms are inventions (the 6513a0 draft says
so), so look for one range more in one of the pointer's blocks first. A named pointer also counts in the function's
locals count.
