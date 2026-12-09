# A getter argument is loaded ahead of a call in the same argument list

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-14.

Family: calls

**Symptom:** in a call with another call among its arguments (`BlendAnimation(clump, pInfo->m_animGroup,
pInfo->GetCrouchReloadAnim(), 4.0f)`), the original loads the plain argument into a callee-saved register (`mov edi,
[ebx+1Ch]`) before it calls the inner function, and ours loads it after the call into a scratch register. Because that
register is taken, the original keeps another pointer (here pWeaponInfo) in a different callee-saved register for the
rest of the function, so the whole function's registers come out turned round, one function-wide difference from one
argument.

**Try:** write the plain argument as its inline getter (`pInfo->GetAnimGroup()`): cl then evaluates it ahead of the
sibling call and holds it across it. `CTaskSimplePlayerOnFoot::ProcessPlayerWeapon` (6859a0) matched with
`GetAnimGroup()` in its two reload calls, where Android reads `m_animGroup`, plus Android's own `GetRwObject()` in the
ducking stealth path (with `m_pRwObject` there, 55 more instructions came out with other scratch registers). Its last
difference was `CPad::WeaponJustDown` returning `Bool8` where Android's returns `bool`: passed to a `bool` parameter
the result was converted (`test al, al; setne al`); returning `bool` keeps WeaponJustDown's own bytes and the build.
