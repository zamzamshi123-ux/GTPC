# MAX with the variable first stores it back unconditionally

Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-14.

Family: flow

**Symptom:** a clamp of a byte member, `m = MAX(k, m)`, compiles to a store only on the clamping path (`cmp al, 6; jae
skip; mov eax, 6; mov [m], al`), where the original loads, widens and stores on both paths (`cmp al, 6; movzx eax, al;
ja keep; mov eax, 6; keep: mov [m], al`).

**Try:** swap the macro's arguments, `m = MAX(m, k)` (`m > k ? m : k`): cl 13 then keeps the unconditional store. The
original's `ja` (keep m when it's greater) is the test written that way round. CCarAI::TellCarToRamOtherCar,
TellCarToBlockOtherCar and TellCarToFollowOtherCar (41c8a0, 41c900, 41c960), where Android writes `MAX(6, CruiseSpeed)`.
