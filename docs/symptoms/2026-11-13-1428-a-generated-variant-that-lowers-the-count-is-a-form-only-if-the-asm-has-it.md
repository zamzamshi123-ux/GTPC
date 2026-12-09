# A generated variant that lowers the count is a form only if the original's instructions are that form's

Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.

Family: tools

**Symptom:** a mechanical variant of a draft (a vector copied member by member, a float literal made a double, a clamp
as a macro, a `for` as a `while`) lowers the count of differing instructions by a third, and it looks like a finding.
`CPlayerPed::FindWeaponLockOnTarget` (60dc50) went from 60 to 36 with `CVector vecForward = m_pMat->GetForward();`
written as three member stores; `CTrain::ProcessControl` (6f86a0) from 19 to 17 with `PositionOnTrack < 0.0`;
`sub_5d8590` from 68 to 48 with `vecMove = CVector(...)`, `vecForward = atomicLtm->up` and a `MAX`.

**Try:** read the original's instructions at the changed statement before keeping anything. In 60dc50 the original
copies through one pointer (`add eax, 10h; mov ecx, [eax]; mov edx, [eax+4]; mov eax, [eax+8]`), which is the whole
copy the draft already had: the member stores only moved a register choice somewhere else. In 6f86a0 the original's
compare is `fcomp dword ptr` (the float zero), and the variant's `qword` one is itself a difference: the count fell
because a sequence diff re-aligned. In 5d8590 the constructor adds copies through a temporary the original doesn't
have. Of 61 variants that lowered a count in ch23's sweep (5172 variants over 98 drafts, 4085 compiled, 1801 moving a
draft, no match), the ones that were forms were the comparisons turned round over loops, where the kept or dropped
entry test is in the original to check against (2026-11-13-1428-every-comparison-*). So: a single-change sweep says
which drafts are sensitive to which kind of change (nearly all of them to nearly everything: 1801 of 4085), and is a
way to find a form only where the change leaves an instruction the original can confirm. For the rest, the count
alone is noise of about a third either way. The getter-for-member swap (2026-11-13-0807) is the weakest: 146 of 312
sites compile (the rest are private or protected members), and 20 move 14 drafts, none nearer.
