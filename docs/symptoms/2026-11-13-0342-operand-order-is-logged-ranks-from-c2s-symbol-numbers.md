# Operand order is logged: ranks from C2's own symbol numbers

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: tools

**Symptom:** a draft loads the other operand of an `fmul`/`fadd` first (`fld a; fmul b` against the original's `fld b;
fmul a`), or sums a dot product's terms in another order, and the source order of the operands changes nothing.

**Try:** the logging compiler's `commute` lines (docs/decompiling.md, "Operand order"): the last one for the line and
operation lists the operands with their ranks and the order they were sorted in, and a `commute ... lower` line says the
float lowering put a member read through a pointer last. Of two variables the higher C2 number (`$<n>`) comes first. On
the drafts it explained: IsApproachable (5ea220)'s fDot z product loads `w.z` (`$21`) before `n.z` (`$18`) where the
original loads `n.z` first, so the original's `w.z` had a lower number; PlayerControlFighter (687530)'s squared
components `$616`, `$709`, `$711` hash to `e730`, `0a10`, `0ad0` after wrapping at 16 bits, hence x, z, y; FightHitCar
(61d0b0)'s mass is read through a pointer and goes last at `lower` unless bracketed (a `paren` the lowering leaves
alone, #2055). Check which of a kind (constant, single, computed), the pointer swap or the numbers decides it before
reordering statements.
