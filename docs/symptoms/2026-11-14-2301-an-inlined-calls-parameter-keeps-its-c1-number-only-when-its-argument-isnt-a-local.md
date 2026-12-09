# An inlined call's parameter keeps its c1 number only when its argument isn't a local

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: locals

**Symptom:** two `(sub ...)` trees that differ only in which inlined getter's return temporary they read (the four
GetPosition() pointers of a written-out `Sqrt(dx*dx + dy*dy)`) pair the other way round from the original at some
sites and not others. Their commute ranks' top two bits are the temporaries' C2 numbers mod 4 (`80a.bb32` for 3838,
`80a.fb34` for 3839), so the higher number goes first unless the pair wraps (3 against 0, which already happens at
UpdateCarAI's line 1028, 3607/3608). The numbers are c1 (locals class, ida/pool kit `hk.py sym free`), so what moves
them is how many c1 numbers are still held when the inliner reaches the site.

**Try:** count the held c1 numbers between the c1 pool's start and the site, as these decide it (CCarAI::UpdateCarAI
41da30, top9): each inlined getter's reference return temporary keeps one; a parameter keeps one only when its argument
is a member load or a call (`pVehicle->AutoPilot.pTargetEntity->GetPosition()`'s `this`, `CMaths::Sqrt` of a sum of
FindPlayerCoors() terms), and is freed again, its number reused at once, when the argument is a local or an expression
of locals (`GetPosition()` on `pVehicle`, `FindSwitchDistanceClose(pVehicle)`, `CMaths::Sqrt(Distance * 2.0f)`). A call
whose result is unused is turned down by the inliner (`go=0`, no numbers at all), and a named local is numbered at the
function's start, so neither works as a local probe. One more held number ahead of a site that sits at its pool's last
two numbers pushes the second temporary into the next c1 pool (a multiple of 32, so 0 mod 4), and every c1 number after
it one place on, which can flip a later site in another pool at the same time.
