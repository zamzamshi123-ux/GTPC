# 2026-11-07: CPlane's small functions

**Done:** #279: 17 of 25, the stubs, destructors, ProcessControl, Render, Fix, gear and door functions, the two zone tests, and the
ambient plane functions that aren't generation. `CPlane` has its layout and virtuals.

**Learned:** the zone tests' coordinates are this file's own `const`s, read in `.rdata` from `871a78`, so Android's `TestCoors -
CVector(...)` with a literal becomes member-by-member subtraction. PC's OpenDoor also moves the door of model 513 by its change in angle,
behind a byte in bss that nothing writes, as with `CBmx`'s (`unk_c1cafc`).

**Next:** the constructor, ProcessControlInputs, ProcessFlyingCarStuff, PreRender, VehicleDamage, FindPlaneCreationCoors, BlowUpCar and
DoPlaneGenerationAndRemoval, all still in asm and released.
