# A dead store in a location list is a symbol cl counts

Family: locals

**Symptom:** a local that Android's text declares and never uses has a location list in libGTASA's DWARF with constant
values (CAECollisionAudioEntity::ReportCollision's `bBottomedOut`: `=0` from the vehicle test, `=1` from inside it),
and cl needs a form the DWARF contradicts somewhere else in the function, one symbol number off (the DotProduct order
of #3487). The values look like LLVM noise for a variable that's never assigned, but they aren't: an r15c splice into
Android's file of `bBottomedOut = FALSE;` before the test and `bBottomedOut = TRUE;` first in its block reproduces the
list, while `Bool8 bBottomedOut = FALSE;` gives a const_value and stores in the inner arms give `const 0`. All 980 bytes
stay the same under r15c, as the stores are dead.

**Try:** run vdep's splice test (`var.py`, docs/symptoms 2026-11-19-2311) on where the stores go, and land the placement
that reproduces the location list. Under cl 13 the dead stores leave no code but number the local in the locals class,
which moves every front-end temporary after it by one: with them, ReportCollision (4dba10) matches with the DWARF's
`DotProduct(*pvNormal, pVehicle->GetMatrix().GetUp())`. Where a reference-temporary operand order is one number off,
compare libGTASA's location lists for locals Android leaves unused before adding anything.
