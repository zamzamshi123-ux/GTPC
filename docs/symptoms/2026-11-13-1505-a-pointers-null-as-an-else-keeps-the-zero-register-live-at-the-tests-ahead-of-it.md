# A pointer's NULL written as an `else` keeps the zero register live at the tests ahead of it

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** the original has 0 in a callee-saved register from the function's top, compares a value with it and
pushes it as a call's `0` argument (`cmp eax, esi; jne; push esi; call`), and then puts that call's result in the
same register. The draft has the zero in that register too, as a pointer's NULL, but tests and pushes the other
register (`test eax, eax; jne; push eax`). `CPlayerPed::FindWeaponLockOnTarget` (60dc50): `CPad *pPad = NULL; if
(GetPedType() == PEDTYPE_PLAYER1) pPad = CPad::GetPad(0); else if (... == PEDTYPE_PLAYER2) pPad = CPad::GetPad(1);`.
A probe store of a zero ahead of the tests doesn't bring the register back (ch14's note in that draft).

**Try:** assign the NULL last, in an `else` after the tests (`CPad *pPad; if (...) pPad = GetPad(0); else if (...)
pPad = GetPad(1); else pPad = NULL;`). The constant's live range ends at its last use. With the initialiser first
that last use is the copy into the pointer: from there the register is the pointer, not the constant, so a compare
with 0 is a `test` and the `0` argument is pushed from the register just compared equal to it. With the NULL in the
`else` the constant is still live at the compare and at the push, both use its register, and the pointer takes it
over afterwards. That hunk went (47 differing instructions to 45; the function is still a draft). So when a NULL
test or a zero argument sits between a pointer's declaration and its first real assignment and the original uses the
zero register there, the pointer isn't initialised where it's declared. The same function's tag search has the
picture again (five `false` arguments pushed from esi, which then is pBestTag's NULL) and that one isn't found:
`pBestTag = NULL` after the call, as the draft has it, gives immediates, and at the declaration is worse.
