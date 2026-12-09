# A scratch pick in code the cross-jumper deletes still turns the round robin

Folded into docs/decompiling.md#scratch-registers on 2026-11-15.

Family: locals

**Symptom:** the scratch registers are one turn of eax/ecx/edx off from some instruction on, every instruction ahead
of it is the original's, and the picker log (docs/symptoms/2026-11-15-0912, rothook) shows no pick between the last
agreeing one and the first wrong one that could be removed. The round robin runs before the cross-jumper (tail merging)
and the late layout pass, so a pick made in an arm that is later replaced by a jump into an identical copy elsewhere
still moved the pointer, though the arm's code is gone from the output. The original can hide a turn this way, and so
can ours: a pick logged for a source line with no instruction of its own in the listing is one of these.
`CTaskComplexEnterCar::CreateNextSubTask` (63e990): the door-not-ready FINISHED arm's pPed load is such a pick in both
(its arm becomes the `je` into the ecx FINISHED stub), and the original needs exactly one more, taking edx, right after
it. Giving the bike path its own `CreateNextSubTask_AfterSimpleCarAlign` call makes that pick (its vtable load, deleted
by the cross-jumper, as the ALIGN case's copy is the same code) and the ALIGN case's load then takes the original's eax,
though the call moves pPed out of ebx elsewhere and libGTASA has no row for it.

**Try:** line the logged picks up with the original's registers (`~/.cache/gtasa-pc/helpers/rotsweep/pmap.py <picks>
<cod> <try-func --diff> <base> <first line>` maps each pick by its source line and destination register). When the
missing or extra pick has to sit where the final code shows nothing, look for a statement whose code the cross-jumper
or the jump optimiser would merge away: a duplicated call or store in an arm that ends like another one.
