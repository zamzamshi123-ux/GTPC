# A float local updated in place keeps the quotient and the fraction in one slot

Folded into docs/decompiling.md#the-stack-frame on 2026-11-15.

Family: locals

**Symptom:** the original computes `t`, stores it (`fst [s]`), calls `floor`, then `fsubr [s]; fstp [s]`: one slot holds
both the quotient and the fraction, and the fraction is ready before the next statement's call. Ours keeps `t` in one
slot and the floor's result in a `$T` of its own, and subtracts only where the value is used, after the next call.
The two temporaries then repack the whole frame list, so the first difference is a slot offset at the top.

**Try:** write the variable as updated in place, `x = t; x -= CMaths::Floor(x);`, instead of `x = t - Floor(t)`.
In one expression cl carries the subtraction forward into the variable's use and keeps the floor's result for it; a
variable assigned twice can't be carried forward. CWaterLevel::RenderWakeSegment (6ea260) matched this way. Its
libGTASA rows have one line per coordinate, so the two statements are on one line there.
