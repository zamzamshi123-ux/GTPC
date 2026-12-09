# 2026-11-13: CVehicle::ProcessBoatControl matches, with two count workarounds (ch13)

**Done** (#22, Game/Vehicles/Vehicle.cpp): `CVehicle::ProcessBoatControl` (6dbce0, 5200 bytes, and its unwind
funclet) matches; it was 4 bytes off. `CVehicle::AddSingleWheelParticles` (6de880) is unchanged at 24 bytes, with a
note. `DoVehicleLights` (6e1a60) not started.

**Learned:** the 4 bytes were one term of the Skimmer's forward speed, whose factor order follows the symbol numbers
of DotProduct's two arguments mod 8 (`$1268`, `$1267`): 4 more or fewer symbols ahead of it. `(float)fabs(x)` for
`CMaths::Abs(x)` at four sites ahead of it gives that count (one or two sites don't), and `fabsf(x)` moves nothing
(docs/symptoms/2026-11-13-0827-a-float-cast-fabs-for-cmaths-abs-moves-the-symbol-count-and-fabsf-doesnt.md). The
getter forms that settled TaskPlayer.cpp's two functions today (#2185, #2187) didn't move this one.

In AddSingleWheelParticles the three colour stores are each one place earlier in the original, ahead of the integer
instruction they share a cycle with, so it's the stores' priority and not one scheduler tie. Five forms of the
statements didn't change it (in its comment).

**Decided:** accepted as a FAKEMATCH: `(float)fabs` at the four move-speed tests (#2189, new) and the turn
resistance's two brackets, which were already in the draft (#1766). Neither changes what the code does. The three
includes the draft had under `#ifdef NONMATCHING` (Boat.h, Floater.h, WaterLevel.h) are now compiled in the matching
build; the full build and `try-func.py --all` are clean with them.

**Next:** a natural form for the count (#2189); AddSingleWheelParticles' stores; DoVehicleLights.
