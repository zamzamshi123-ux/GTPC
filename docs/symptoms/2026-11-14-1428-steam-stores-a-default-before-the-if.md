# Steam stores before the if what Android sets in one arm

Folded into docs/decompiling.md#dual-matches on 2026-11-15.

Family: order

**Symptom:** a store that Android's text makes inside one arm of an if/else is, in Steam's VC10 build, a store before
the test (`fld 1e9; fstp [ebp-14h]; test bl, bl; je`), and cl 13's code from Android's form schedules it one block
late. `CCarCtrl::GenerateOneRandomCar` (430050): Android sets `ClosestZ = 1.0e9f` at the top of the `!bIsBoat` arm; Steam
stores it before `if (bIsBoat)`, and lays the boat arm's `!GetWaterLevel` delete-and-return first. Steam's stores of
declaration initialisers also run in declaration order: its three bools are initialised bTopDown, bMadDriver,
bNoPoliceChasing, the reverse of Android's declarations.

**Try:** move the store above the if (the boat arm then overwrites it), turn the water test round so the then-arm is the
delete, and declare the bools in Steam's order: cl 13 166 -> 40 -> 19 masked instructions (9 with `DirX = DirY =
0.707f;` as one chain and main's CVector). The same draft's bound radius, which Steam loads into a slot before
GetPosition()'s test, is Android's `GetBoundRadius()` getter where the draft read `GetBoundSphere().m_fRadius` (40 ->
21).
