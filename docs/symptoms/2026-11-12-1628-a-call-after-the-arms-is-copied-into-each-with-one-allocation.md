# A call after an if-chain's arms is copied into each arm, with the same registers in every copy

Folded into docs/decompiling.md#the-block-layout on 2026-11-15.

Family: flow

**Symptom:** an if-chain whose arms each set a member and a pointer, followed by a call on that pointer and the end of
the function, has in the original one full copy of the tail in every arm (the call, the stores after it, the epilogue
and `ret`), and every copy uses the same registers (`mov dx, [esi + mode]; mov [esi + 0C38h], dx; mov eax, [Players];
mov ecx, [eax + 58Ch]; push edi; mov [edi], ecx; call RegisterReference`). Yours either merges two arms into one with a
`jmp` (cross-jumping), or has the copies with registers that differ arm by arm (`cx`, `ax`, `edx`) and a `push edi`
hoisted above a test. `CCamera::RestoreWithJumpCut` (50bab0, #26) was 85 bytes off that way, written with the call in
every arm.

**Cause:** the call is written once, after the arms, and every arm assigns the pointer itself, including both arms of
the inner `if`:

```cpp
if (CWorld::Players[0].pPed->m_pMyVehicle == CWorld::Players[1].pPed->m_pMyVehicle)
{
    if (m_bAllowShootingWith2PlayersInCar)
    {
        m_iModeToGoTo = m_ModeForTwoPlayersSameCarShootingAllowed;
        pTargetEntity = CWorld::Players[0].pPed->m_pMyVehicle;
    }
    else
    {
        m_iModeToGoTo = m_ModeForTwoPlayersSameCarShootingNotAllowed;
        pTargetEntity = CWorld::Players[0].pPed->m_pMyVehicle;
    }
}
else
{
    m_iModeToGoTo = m_ModeForTwoPlayersSeparateCars;
    pTargetEntity = CWorld::Players[0].pPed->m_pMyVehicle;
}
// ... the not-both-in-a-car arm
pTargetEntity->RegisterReference(&pTargetEntity);
```

The call's block is allocated once and then copied into each arm, which is why every copy has the same registers. Measured
on the function (try-func, `/DNONMATCHING`):

| Form | Bytes off |
|---|---|
| the call in each of the four arms | 85 (registers differ arm by arm, `push edi` hoisted) |
| the call once after each outer arm (three places), or after the both-in-a-car block and in the other arm (two) | 123 |
| the call once, with Android's single `pTargetEntity =` after the inner `if`/`else` | 128 (the separate-cars arm jumps into the second) |
| the call once, the pointer assigned in each of the four arms | 0 |

**Try:** where the original has the same tail copied into several arms with identical registers, write the tail once
after the arms, and look for a statement that Android hoists out of two arms: putting it back in each arm keeps them
from being cross-jumped into one.
