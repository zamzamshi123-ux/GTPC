# 2026-11-13: Vehicle.cpp's large drafts read against the asm (ch11)

**Done** (#22, Game/Vehicles/Vehicle.cpp):

- `CVehicle::DoHeadLightBeam` (6e0e20) matches. The vertex loop takes its alpha from a local set ahead of the macro
  (FAKEMATCH #2165: Android has a `?:` in the macro's argument); the five vertices written out match too.
- `CVehicle::DoVehicleLights` (6e1a60), still a draft: 2531 to 1585 bytes off, 223 to 108 aligned lines, now the
  original's size. The lights-off arm's tail lights take `bForcedOff || !bUseRR` like the other arm's, and the 16 and
  32 flags clear the left light first.
- `CVehicle::FlyingControl` (6d85f0), still a draft: 8180 to 5965 bytes off, 1194 to 546 aligned lines (some 800 to 163 with
  the stack offsets masked), from about twenty statements read off the x87 code (its comment lists them).

**Learned:**

- A flag `||`ed into an argument in an arm where it's known false leaves no test, but stops cl sharing the rest of the
  argument between two calls (docs/symptoms/2026-11-13-0721-a-not-worked-out-again-...).
- A `?:` in a macro's argument is worked out per copy of an unrolled loop; the tell is the count of shifts, not the
  order of the stores (docs/symptoms/2026-11-13-0721-a-select-in-an-unrolled-loops-...).
- DoVehicleLights' remaining difference has one cause, inside the two inlined `DoHeadLightEffect(1, ...)`: the
  original has an integer range for dotProd's bits (in ebx, loaded once for both RegisterCorona calls) and works
  lightFxId1 out at its call. The logging compiler shows no such range in ours and lightFxId1's whole range at
  priority 12. Taking the `if (m_bLightOnFR)` off the first call makes the range appear (`_dotProd$ prio=16 -> ebx`),
  so it's made by the optimiser and depends on the code round the inlined body, not on DoHeadLightEffect's text
  (reordering or bracketing its two ids changes nothing, and it still matches by itself).
- FlyingControl's remaining differences are operand order in products and three registers in a ring. m_fTurnMass is
  last in each of the original's products; ours reads it through `tv3799` (rank `c008`), and a temporary whose number
  is 0 mod 4 would be last, so one to three temporaries are still missing or extra somewhere.

**Decided:** the alpha local keeps a FAKEMATCH tag, as the written-out form matches as well and neither is Android's.
The loop was kept as the nearer to Android's text.

**Next:** FlyingControl's HeliMinimumTilt blocks, the cheat's control block and the stall and form lift section
weren't read statement by statement; the two wind tilt forces negate fForceOffset before the product in the original
(`fld / fchs / fmul`), which no form tried gives. For DoVehicleLights, find what in the caller gives dotProd its
integer range.
