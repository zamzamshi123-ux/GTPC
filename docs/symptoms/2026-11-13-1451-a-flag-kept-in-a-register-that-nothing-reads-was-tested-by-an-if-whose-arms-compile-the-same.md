# A flag kept in a register that nothing reads was tested by an `if` whose arms compile the same

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: flow

**Symptom:** the original clears a byte register at entry and sets it in one branch (`xor bl, bl` ... `mov bl, 1`), and
no instruction reads it; ours has no flag, so every callee-saved register after it is another one. `CWeapon::FireSniper`
(73aac0), 730 bytes: `bFiredByPlayer` in `bl` and `this` in `ebp`, where Android's source sets the flag and never reads
it. A read after the `return`, an empty `if`, `volatile` and a second `if` on it had all been tried: cl drops a flag
nobody reads, or threads a test of it (`retarget known`), before it gives registers out.

**Try:** an `if (flag)` with the same statement in both arms. The arms survive the optimiser and register allocation
and are joined by the cross-jumper afterwards, and the test goes with them, so the flag has its register and nothing
left to read it: the log has `node ... _bFiredByPlayer$ prio=9 ... free: ebx`, then `merge hoisted n=9 lines 2754-2754`
(the arms) and `retarget skip jmp@2751` (the test's jump)
(docs/symptoms/2026-11-13-1231-a-test-with-no-jump-* is the same thing with the test left behind). To
find which statement, see where the flag's register is next used for something else: here `ebx` holds a matrix pointer
from the StartShake_Distance arguments on, so the test was between the camera-mode tests and there. Of the statements
in that stretch only the velocity's matched:

```cpp
vecShotVelocity.Normalise();
if (bFiredByPlayer)
    vecShotVelocity *= 16.0f;
else
    vecShotVelocity *= 16.0f;
```

(also with `Normalise()` in the arms). The same `if` round `GetWeaponInfo` was 681 bytes, round `AddBullet` 612, round
the moon's store 577, and at the end of the function 743 with the flag on the stack; `*= bFiredByPlayer ? 16.0f :
16.0f` and a speed local set in both arms fold early and the flag goes (733). The asm proves the test, not which
statement it held, so it's FAKEMATCH #2269.
