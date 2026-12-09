# A join's float store behind the flag's test is a macro's brackets in the arm that lacks them

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** two arms of an `if`/`else` each end by assigning the same float local, cl merges the two `fstp`s into the
join, and the join then tests a flag. The original has `mov al, flag / test al, al / fstp local / je`, the draft `mov al
/ fstp / test / je`, and nothing else differs. `CCam::Process_AimWeapon` (521500), 6 bytes: fAimAngleAlpha after the
melee and non-melee arms, ahead of `if (ResetStatics)`.

**Try:** read the join's `sched node` lines. In the draft the join started with the `fstp` alone (`merge sunk n=1` in the
block log), ready in cycle 0 with the flag's load. The non-melee arm ends in `CMaths::ATan(...)`, whose result leaves a
`#615` pseudo-instruction ahead of its `fstp`; the melee arm ended in `fAimAngleAlpha = fAimAngleAlpha * (PI /
180.0f);`, which leaves none, so only the `fstp` was common to both. With Android's `DEGTORAD(fAimAngleAlpha)` there
(the macro is `((x) * PI / 180.0f)`, and its outer brackets are a `#615`) both arms end in `#615`, `fstp`, both nodes
sink into the join, and the log has

    n=1 prio=4096 #615   n=2 prio=3073 fstp _fAimAngleAlpha$   n=3 prio=38912 mov al, [esi+10]   n=4 test al, al
    cycle=0 -> 3   cycle=1 -> 4   cycle=2 -> 1 2

the `fstp` waits for the pseudo-instruction, which loses to the load and the test. Brackets round only alpha's product
give the same join but move a blend further down (14 bytes), as they renumber C2's temporaries: both lines through the
macro is the form that matches. So when a store merged from two arms is scheduled later than the draft's, compare what
each arm's last statement ends in, and look for a macro Android uses there that the draft wrote out.
