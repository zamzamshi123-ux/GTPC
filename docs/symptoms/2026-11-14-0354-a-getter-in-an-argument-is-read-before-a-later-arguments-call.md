# A member read through its getter in an argument is read before a later argument's call

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.

Family: order

**Symptom:** `f(p->m_member, g())`: the original loads the member before it calls `g` (`mov edi, [edx+esi+5a0h];
mov ecx, esi; call g; push eax; push edi`), where cl only takes the member's address before the call and loads it
after (`lea edi, [edx+esi+5a0h]; call g; push eax; mov eax, [edi]; push eax`). A local for the member
(`T t = p->m_member; f(t, g());`) gives the original's order, but the original's DWARF has no such local.

**Try:** read the member through its inline getter, `f(p->GetMember(), g())`. In `CPlayerPed::MakeChangesForNewWeapon`
(60b460), `CWeaponInfo::GetWeaponInfo(GetWeapon()->m_eWeaponType, GetWeaponSkill())` differs by 103 bytes and
`GetWeaponInfo(GetWeapon()->GetWeaponType(), GetWeaponSkill())` matches, with no local. In
`CPlayerPed::DoesTargetHaveToBeBroken` (60c0c0) the DWARF's `float fLength = (a - b).Magnitude();` with
`pWeapon->m_eWeaponType` in the `GetWeaponInfo(..., GetWeaponSkill(...))` call differs by 191 bytes, and with
`pWeapon->GetWeaponType()` (as Android has it) it matches. The DWARF lists the inlined `CWeapon::GetWeaponType` calls,
which is the hint: where it shows a getter inlined, use the getter, not the member.
