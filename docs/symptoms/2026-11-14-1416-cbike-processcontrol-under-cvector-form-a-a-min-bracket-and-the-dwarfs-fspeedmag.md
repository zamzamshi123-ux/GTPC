# CBike::ProcessControl under CVector's form A: a MIN bracket out, the DWARF's wheelie-arm fSpeedMag in

Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.

Family: floats

**Symptom:** with Vector.h in form A (2026-11-14-1129, 1226, 1327: MagnitudeSqr defined after the class with
`return (x * x + y * y + z * z);`) and the static-frames test bracketed as libGTASA's columns show,
`CBike::ProcessControl` (6b9250) differed in three places: the `m_vecAveGroundNormal +=` z term (+1561), the first
wheelie chain's `m_fMass`/`m_fBarSteerAngle` factors (+32f5) and the squares of `fSpeedMag = m_vecMoveSpeed.Magnitude()`
in the stoppie arm (+350e, line 1744).

**What decides each** (logging cl, `commute` lines, read with a copy of solo33's tvwhy.py):
- +32f5: `m_fBarSteerAngle` is read through C2 address temporary F, first numbered at line 927 (`RideAnimData.m_fBarSteerAngle
  += ...` in the side-stand branch). It needs F = 3 mod 4: main has tv5271, form A tv5273.
- +1561: the `+=`'s pair is this->z's address temporary E (straight-line, numbered before line 1158) against the wheel
  loop's pointer L (numbered after the whole function). L must rank at least as high as E mod 4: main has 5721/9213 (a
  tie, which keeps the original's order), form A 5723/9217.
- +350e: the squares hash `(n * 0c0h + 30h) mod 10000h` and are summed in hash order, so the three must not wrap:
  main has tv6817/6821/6825, form A 6821/6825/6829 (the last wraps). Line 1644's squares are the same kind (tv6447 on
  form A); by that hash they keep their order from about tv6144 to 6477, and +33 there (6480) turned them.
- Each bracket round a MagnitudeSqr() under form A is one node, but where it was the one that filled a pool it cost 33
  (`(m_vecMoveSpeed.MagnitudeSqr())` at line 914 moved every later number by 33, two of them by 34). A bracket round
  `DotProduct(...)` at line 1687 moved only the later ones, by 1, and one at line 1751 only L.

**What fixes them, with the original's text:**
- `TurnResistance.x -= MIN(fMinWheelieDampingMod, (fWheelieDampingMult * CMaths::Abs(...)));` (line 787) had a bracket
  round MIN's second argument that Android's text lacks (it came in with #1813 to match on main, untagged). MIN expands
  its arguments twice, so it was two paren nodes ahead of F and E. Without it F is tv5271, E/L 5721/9215, and +1561
  and +32f5 are the original's. Only line 1744 is left (tv6819/6823/6827).
- The DWARF has a `fSpeedMag` local in the wheelie arm (line 3326, where Android declares
  `float fSpeedMag = m_vecMoveSpeed.Magnitude();`). PC's code works the length out again at both of its uses
  (with Android's uses the function is 34 bytes shorter), so the local is written without its uses: its Magnitude is
  dead code, but its IL comes before line 1744 and moves the squares past the wrap. As a named local it is also one of
  the eight symbols FAKEMATCH #2345's unused locals stand for, so one of them goes (seven left). With all three
  (bracket out, fSpeedMag in, nUnused7 out) the function matches. With fSpeedMag used in the first `Magnitude()` it's
  15 bytes off (+350e, +360b); in the second, 793.
- Under form A `fFriction = m_fBrakePedal * pHandling->fBrakeDeceleration * CTimer::GetTimeStep();` (Android's order,
  which the columns show) gives the same bytes as ours turned round, so it's back to Android's.

**Also seen:** `(eSkidmarkType)` on `GetSkidmarkType` (Android returns the enum) is no node. `if (nNoOfContactWheels)`
for `> 0` turns `jbe` into `je`. Android's shake block (`&& m_vecMoveSpeed.MagnitudeSqr() > 0.1f * 0.1f`, two
MagnitudeSqr) and wheelie arm (fSpeedMag used twice) aren't PC's code. Declaring `bSkipPhysics` at the top stores it
at the top; dropping `!bSkipPhysics &&` changes registers from +3ce on.

**Try:** when a header change moves a long function's temporaries, read which of F/E/L/squares each diff hangs on,
then look first for brackets an earlier pass added for the old header (they're untagged when they came with a draft's
match), and for locals the DWARF lists that the source lacks: a dead local's initialiser still counts its nodes.
