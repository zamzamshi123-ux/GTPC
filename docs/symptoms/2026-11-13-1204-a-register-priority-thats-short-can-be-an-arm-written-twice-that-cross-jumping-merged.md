# A register priority that's short can be an arm written twice, which cross-jumping merged

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** a draft is the original's instruction for instruction except for registers, and the allocator's log says
why but no statement is missing: a zero constant with one store in its range has weight 0 and stays an immediate where
the original keeps it in a register (`xor ebx, ebx`, `cmp reg, ebx`, `mov [eax + 34h], ebx`), or `this`, referenced
once after entry, is coloured last (-5 against 12) and takes the last register where the original gives it the second.
A probe (one more store of zero, 2026-11-13-0551) gives the original's bytes plus the probe. The block the short
range is referenced in is reached by several tests joined by `||`: `jcc`s from each test to one label, the last test
falling into it.

**Try:** write the arm once per test, or per group of tests, as an `if`/`else if` chain with the same body in each.
Register allocation runs before cross-jumping, so each copy's references count (two stores of zero give weight 1,
three bodies give `this` three times the references), and cross-jumping then merges the identical copies into one,
the last fallen into, which is the `||` layout. Nothing but the registers shows how many copies there were.
`CTaskComplexKillPedOnFootArmed::ControlSubTask` (62cce0): `if (three range tests) ChangeFiringTask(FTASK_END...);
else if (!LineOfSightClearForAttack(pPed)) ChangeFiringTask(FTASK_END...);` matches (as do the 1+3 and 2+2 splits; four
copies and 1+2+1 are 26 lines off). `CTaskSimpleFightingControl::MakeAbortable` (61dd00): the collision block once
each for the vehicle, object and building events matches, and only that split does (1+2 and 2+1 are 37 bytes off).
Android has one `||` and one body in both, so both are tagged (#2217, #2219). Try each split: the sweep is a few
variants (`fv.py`-style), and where only one matches the bytes have decided it.
