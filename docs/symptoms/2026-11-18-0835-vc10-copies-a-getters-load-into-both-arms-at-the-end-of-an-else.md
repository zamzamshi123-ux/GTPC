# VC10 copies a getter's load into both arms at the end of an else

Family: flow

**Symptom:** the Steam exe has an inline null-checked getter as a select (`lea eax, [ecx + 30h]; test ecx, ecx; jne;
lea eax, [edx + 4]; fld [eax + 8]`), and VC10 compiles the same getter to a branch with the load copied into each arm
(`test ecx, ecx; je; fld [ecx + 38h]; add ecx, 30h; fstp ...; jmp; fld [edx + 0Ch]; lea ecx, [edx + 4]`). The pointer
is still worked out in ecx, though nothing reads it. Seen in `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, Steam
677940), in the gravity block's else arm, `pPed->m_vecMoveSpeed.z = fGravityZStep; vecOffset.z =
pPed->GetPosition().z;`. The same getter earlier in the block, `vecOffset.z = pPed->GetPosition().z;` followed by
more code, is Steam's select in both.

**Try:** the select comes back when the address is taken before the statement ahead of it. With `CVector *pPos =
&pPed->m_pMat->GetTranslate(); if (!pPed->m_pMat) pPos = &pPed->m_transform.GetTranslate();` ahead of the speed store
and `vecOffset.z = pPos->z;` after it, the arm is Steam's but for the store's place (2 lines off, against 11). Steam
has the store inside the select, after the default address and before the test. A reference from the getter taken
ahead of the store gives the select too, but with the registers the other way round (28). These forms are invented,
so Steam's backing for them is weak evidence only, and cl 13 compiled them further from the compact exe here. So the
select in Steam may only show that the load wasn't the last thing in its block.
