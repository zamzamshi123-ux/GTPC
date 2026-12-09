# An inline getter is one more C2 symbol, and that count orders a sum's terms: read the public member directly

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** a three-term sum (a `DotProduct`, a `MagnitudeSqr`) adds its terms in another order than the original, no
form of the statement moves it, and earlier fixes for one sum (a vector built member by member, a `DotProduct`'s
operands turned round) break another. The `commute` line shows operands with high numbers (`$T44040+0$616` against
`$T44040+4$709`), whose hashes wrap at 16 bits. `CTaskSimplePlayerOnFoot::PlayerControlFighter` (687530) summed its
break-fight distance x, z, y where the original has z, y, x, with three earlier bends keeping the dot products right.

**Try:** count the inline getters ahead of the sum. Each call of an inline getter (`GetPlayerData()`,
`GetWeaponLockOnTarget()`, `GetPedIntelligence()`) leaves one symbol in C2's tables for its result, where a direct read
of the member (`pPlayerPed->m_pEntLockOnTarget`) leaves none, and the code is the same either way. Measure first: swap
N getter calls for the raw read (`(*(T **)((char *)p + off))->`), a few lines at a time, and see which count gives the
original's order. In 687530 the eight `GetPlayerData()` of the lock-on branch, and no fewer, did; then the natural form
with that count was the public members read directly, all seven reads (five `m_pEntLockOnTarget`, two
`m_pPedIntelligence`), with `GetPlayerData()` kept, and with it Android's constructors and `DotProduct` operand orders
all came back (the three bends were compensating for the count). Removing any one of the seven breaks it again. Android's
getters are its decompiler's choice, as an inline getter leaves nothing in a binary, so the count is the only evidence
there is for which the original used.
