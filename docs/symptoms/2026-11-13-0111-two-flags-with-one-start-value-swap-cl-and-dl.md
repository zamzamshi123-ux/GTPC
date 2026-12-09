# Two flags with the same start value swap cl and dl: declaration order and && order together

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** two bool locals that start `true` (`mov cl, 1; mov dl, cl`) and are cleared in different arms
(`xor cl, cl` / `xor dl, dl`), with every later test the same as the original's except that the two registers are the
other way round. Seen in `CPed::ProcessEntityCollision` (5e2530): the blocked-points flags `bUseBlockedPoints`,
`bUseUpperPoints` (and `bUseLowerPoints`, kept in a stack slot), cleared by the fallen-down and ducking tests.

**Try:** the declaration order AND the order of the flags in each `&&` test, as a grid (3! orders x the two tests' `&&`
orders: 24 variants, one batch). Each alone had been tried before without effect. Here the original's registers came
from Android's declaration order (blocked, upper, lower) with the upper-arm tests reading
`bUseBlockedPoints && bUseUpperPoints`: the flag tested first got cl. One other grid cell came within 3 instructions;
everything else was further off.
