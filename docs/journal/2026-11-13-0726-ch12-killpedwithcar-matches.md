# 2026-11-13: CPed::KillPedWithCar matches, read from the frame log (ch12)

**Done:** `CPed::KillPedWithCar` (5f0360, #237, 4032 bytes) matches. It was a draft with one more stack slot than the
original and one spot of scheduling.

- The frame: lining the draft's listing up with the diff gave each local's slot in the original. `fPedRelativeHeight`
  was in two slots (two variables), and the original's sets of 4-byte locals only come out of cl's packing if the
  knocked-up arm keeps the height to rise to in `fVehicleTop` and the distance in `fVehicleRear`. With those two reuses
  the frame is the original's (2450 bytes off to 30).
- The last 30 bytes were the order of `ApplyForce`'s argument copies: the scalar written ahead of `vecImpact` with no
  brackets has one scheduler node fewer and gives the original's order.

**Learned**
- A local whose references sit in two of the original's slots is two variables; a set of locals the packing can't
  build is partly one variable (docs/symptoms/2026-11-13-0726-a-local-*).
- A bracket's `#615` changes the scheduling inside an uncapped region too (docs/symptoms/2026-11-13-0726-a-bracket-*).

**Decided:** no FAKEMATCH tag on the two reused locals: the names are Android's and the reuse is what this binary's
frame shows, where Android reuses two other locals for the same values. The PR says so, for an Android issue if the
maintainer wants one.

**Next:** the other drafts on ch12's list (pathfind.cpp, player.cpp, TaskBasic.cpp, PointLights.cpp, PlayerPed.cpp).
