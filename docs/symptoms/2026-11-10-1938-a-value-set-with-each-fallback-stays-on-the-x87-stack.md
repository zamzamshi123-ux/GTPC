# A float set again with each fallback lookup stays on the x87 stack

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** after each of three `RpAnimBlendClumpGetAssociation` calls the original loads a constant (`fld [0.5]`,
`fld [0.7]`, `fld [0.5]`), pops it again (`fstp st(0)`) before the next lookup when that one found nothing, and compares
the one it kept with `fcom [ecx + 20h]`. Ours stores the times to a stack slot as immediates (`mov [esp + 14h],
3F000000h`) and compares with `fcomp [esp + 14h]`. Seen in `CTaskGangHassleVehicle::ControlSubTask` (6637c0, #259),
with Android's `moveCarTime = 0.5f; if (!pAnim) { pAnim = ...; if (pAnim) moveCarTime = 0.7f; else pAnim = ...; }`.

**Try:** set the value after every lookup, the last one too, even where it's the same:

```cpp
CAnimBlendAssociation *pAnim = RpAnimBlendClumpGetAssociation(clump, ANIM_GANG_SHAKE_CAR);
float moveCarTime = 0.5f;
if (!pAnim)
{
    pAnim = RpAnimBlendClumpGetAssociation(clump, ANIM_GANG_BARGE_CAR);
    moveCarTime = 0.7f;
    if (!pAnim)
    {
        pAnim = RpAnimBlendClumpGetAssociation(clump, ANIM_GANG_KICK_CAR);
        moveCarTime = 0.5f;
    }
}
```

That matched. In the same function Android's `switch` on the push direction (`case 0: case 2:` and so on) became a jump
table where the original compares 0, 2, 1, 3, 4 and 5 in turn, and three `Say` cases were compares of 0, 1 and 2: both
are `if`/`else if` chains in the original, as in `GetTargetHeading` in the same file.
