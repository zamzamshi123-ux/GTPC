# A one-entry location list picks between if/else, init-then-if and assign-in-test forms with the same rows

Family: locals

**Symptom:** a local gets one of two values, and several forms fit libGTASA's rows equally well: an if/else, an
initialiser overwritten in an `if`, and an assignment inside the test. r15c merges the choice into a select on the
`if`'s row in all of them, and the code is the same.

**Try:** compare the variable's location list, entry by entry, under an r15c splice of each form. In
`CWeapon::DoBulletImpact` (73b550, Weapon.cpp; aud6 #3590), libGTASA's `pTestEntityHealth` has ONE entry, r10
[5e0946, 5e094e), the lock-on value before the `moveq`. All four forms give 3004 of 3004 bytes with the select on the
`if` row, but:

| form | location list |
|-|-|
| Android's `CEntity *p = pHitEntity; if (pPed->GetWeaponLockOnTarget()) p = pPed->GetWeaponLockOnTarget();` | r2, r11, r10 (3 entries) |
| ours, `p = lock; if (p == NULL) p = pHitEntity;` | r2, r11, r10 (3) |
| `if ((p = lock) == NULL) p = pHitEntity;` | r2, r11, r10 (3) |
| `CEntity *p; if (lock) p = lock; else p = pHitEntity;` | r10 (1), libGTASA's |

cl gives PC's bytes for the if/else, so it landed, and #3473's site there is gone (afx #3582 had tagged it, after
measuring only Android's form):

```cpp
CEntity *pTestEntityHealth;
if (pPed->GetWeaponLockOnTarget())
    pTestEntityHealth = pPed->GetWeaponLockOnTarget();
else
    pTestEntityHealth = pHitEntity;
```

The rowless declaration line, 1578, is this bare declaration, not the plain copy afx's tag read it as. Where the rows
can't choose, the number of entries in a short-lived local's list can.
