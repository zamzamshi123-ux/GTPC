# cl 13 folds `x * PI / 180.0f` into one multiply, so the folded spelling is never PC evidence and libGTASA's columns decide

Family: floats

**Symptom:** PC multiplies an angle once by a PI/180 constant, so the draft writes `x * (PI / 180.0f)` as "what the
bytes show", where Android has `x * PI / 180.0f` or `DEGTORAD(x)`. Or a macro is left out because PC's code has no
divide for it.

**Try:** don't take the single multiply as a form. cl 13 folds `(x) * PI / 180.0f` into the same one multiply by
PI/180, so the folded spelling, the written-out one and Android's `DEGTORAD(x) ((x) * PI / 180.0f)` usually give the
same bytes, and PC can't choose. clang keeps both operations, so libGTASA's rows can: a multiply and a divide at one
column, the right-hand side's start, is a macro
([11-15-0912](2026-11-15-0912-sector-conversions-and-angle-conversions-are-macros-in-the-columns.md)); each at its own
operator's column is the expression written out. rsw8 (#3853) landed it in `CTaskComplexUseEntryExit::UseEntryExit`
(66c350): libGTASA's `vmul.f32` at 52610a and `vdiv.f32` at 526112 both have row 6789:28, so `pPed->m_fCurrentHeading =
DEGTORAD(m_pSpawnEE->spawnrot);` (TaskGoTo.cpp:3992; rsw8 put a define with #3299's marker above the function), same
bytes, ratio 0.944 to 0.973. `Interior_c::PlaceObject`'s row 1135 is the other kind: `*` at 21 and `/` at 24, so cnm
(#3858) wrote it out, `rot * PI / 180.0f`. About 50 more sites spell the folded `(PI / 180.0f)` (script4, script10,
gamelogic, Camera, sprite2d, cargen, QuadBike, handlingMgr); each is a lead for libGTASA's rows. Still run try-func on
each: the macro's inner `(x)` can move the multiply in PC's schedule
([11-13-2310](2026-11-13-2310-degtorads-inner-brackets-delay-the-angles-fmul.md)), and a constant worked out at file
scope rounds differently from a literal
([11-21-0355](2026-11-21-0355-a-degree-constant-one-ulp-apart-in-pc-and-libgtasa-was-an-expression-cl-folds-in-double-and-clang-per-float-op.md)).

**deg (#3869) swept all 323 sites** (`~/.cache/gtasa-pc/fm/deg/kit/`: `sites.py` finds them, `an.py` reads libGTASA's
multiply and divide by PI, 180 or their quotient per row). Where the row puts both at one column, it landed the macro in
16 functions of 11 files, the same bytes in each, with #3299's marker and the define in the file (since #3908 the
macro is defined once, in Maths.h, and the files keep only the rows in a comment; don't add a define to a file):
gamelogic.cpp's UpdateSkip, five sites in script10.cpp's two ProcessCommands, script13.cpp and two in script4.cpp,
Camera.cpp's AvoidTheGeometry and Process_FollowPedWithMouse, cutscenecamera.cpp's Process_FlyBy, Weapon.cpp's
FireAreaEffect and DoDriveByAutoAiming, handlingMgr.cpp's eight conversions (line-diff 0.877 and 0.852 to 1.0),
QuadBike.cpp's ProcessAI, Shadows.cpp's StoreRealTimeShadow and Ped.cpp's PreRenderAfterTest. Two of them were Maths.h's
constant `* RADTODEG` (script10's GET_CAR_PITCH, Weapon.cpp's FireAreaEffect). The rows sort the other spellings too. A
single multiply by the folded constant with no divide is the pre-folded spelling, and stays (cargen, trafficlights,
GetAngleBetweenPoints, IKChain, fxEmitter, occlusion and others). Two columns is the expression written out (ProcObjects,
QuatToEuler). The 190 existing macro uses all have their multiply and divide at one column, and a constant argument
folds to one load, which says nothing. How the columns read with an operator outside the macro, and with a conversion
that has no row, is in
[11-23-0230](2026-11-23-0230-a-macros-operations-take-the-macro-names-column-and-an-operator-outside-it-keeps-its-own-so-the-columns-show-the-operand-order.md)
and
[11-23-0230](2026-11-23-0230-clang-reuses-a-repeated-conversions-value-only-for-the-same-expression-so-a-conversion-with-no-row-of-its-own-has-the-form-of-the-one-it-reuses.md).

**The macro's brackets can still change cl's x87 order, so try-func every site.** Two sites have rows that back the
macro and bytes that rule it out. lds16 (#3885) tagged both #3818, as PC-side FAKEMATCHes, not RV notes:

- `CCam::Process_AimWeapon` (521500) has `fScreenAngle = (PI / 180.0f) * (FOV * 0.5f);` (Camera.cpp:10214, tag at
  :10211). Row 1968:18 has the multiply by 0.5, the multiply by PI and the divide all at one column, which is
  `DEGTORAD(FOV * 0.5f)`. That and `DEGTORAD(0.5f * FOV)` both leave 14 bytes different from +ee4: cl commutes the two
  products of a sum further down. Camera.cpp's two other sites (:1081, :4336) do take
  `DEGTORAD(Cams[ActiveCam].FOV * 0.5f)`.
- `CBike::ProcessControl` (6b9250) keeps `(pHandling->fSteeringLock * PI / 180.0f)` at Bike.cpp:1427 and 1711, where
  rows 2548:59 and 2890:34 are one column (tags at :1242 and :1530). The macro's bracket round the lone load changes
  how cl stacks a magnitude's two products further down: 14 bytes from +1561 with either site alone, 6 from +2ca7 with
  both (lds16's `tf-bike-1244.log`, `tf-bike-1527.log` and `tf-bike-A.log` in `~/.cache/gtasa-pc/fm/lds16/`). This
  file had read the old comment's "6 bytes, 14 with one" the other way round.

So a one-column DEGTORAD site whose macro changes the bytes gets a #3818 tag (a form libGTASA backs, kept out because cl
13 gives other bytes with it), not an RV note, when the file's other DEGTORAD sites give PC's folded multiply: those
show PC's file used the macro too, so nothing says PC's original differs here. The tag comment gives the row and the
measured difference.

Skipped: script2's GET_CHAR_HEADING and script9's DETACH cases (mobile converts elsewhere), and script9's ATTACH cases,
whose three conversions are cross-jumped into one tail with row 0.

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA or Android contradicts needs no FAKEMATCH tag, and the tags here that rest only on that are
history. The evidence is still how to read what the original wrote.
