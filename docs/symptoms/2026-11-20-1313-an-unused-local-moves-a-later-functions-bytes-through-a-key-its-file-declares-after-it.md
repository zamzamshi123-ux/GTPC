# An unused local moves a later function's bytes through a key its file declares after it

Family: locals

**Symptom:** you add an unused local that libGTASA's DWARF declares, and its own function keeps its bytes, but a
count-fragile function further down the same file stops matching. In Camera.cpp, Process_AttachedCam's `CVector
debugSource, debugFront, debugUp;` breaks Process_DW_HeliChaseCam (51a740, 4 bytes), and
IsTimeToExitThisDWCineyCamMode's `CVehicle *pVehicle;` or Process_1rstPersonPedOnPC's `CColPoint colPoint;` breaks
Process_DW_BirdyCam (51b850). try-func then says it "can't map" BirdyCam's statics. That is only the code moving under
them: their decorated names and the `$S` guard numbers stay the same. The same kind of local is byte-neutral in other
files.

It's crB's release order ([11-12-1507](2026-11-12-1507-symbol-number-windows-are-cls-constant-temporaries-order.md)).
Every declaration takes the next number of C1's per-unit serial: an unused local of any type 1 (float, pointer, CVector,
CColPoint), an unused function-local static 2, a comment or a blank line 0. A fragile function's unused constant
temporaries are released in order of their symbol's number mod 64, so a local moves a function only if one of that
function's keys is declared after it in the file. Camera.cpp is the one unit with such keys after other functions'
bodies:
- `gHCM`'s extern sits mid-file, where the original has it, after Process_AttachedCam and IsTimeToExit. Pads just ahead
  of it give HeliChaseCam's window: gHCM at 0-2 or 7-19 matches, 3-6 and 20-63 don't (28 compiles).
- BirdyCam's `static CVector persistantLampPostPosBirdy[2]` is numbered where BirdyCam's body is, so every function
  above it counts. Its window is 30-62: it is released after gHandShaker (30) and before the constant -1 (63, with the
  higher id).
- ArrestCamOne's "BUSTED" literal is numbered at its first use (518500). By the same order its window should be 38-62;
  this one wasn't swept.

The keys of the other fragile units (PedGroup's ctor, TheText, AudioEngine) are header-born, or nothing DWARF-backed is
declared above them, so their locals were neutral. On current main, nol's own Camera.cpp locals (#3587: TempVec, the
three LookBehind floats, VehicleWidth) put the BirdyCam static at 63, and merged with origin/main 7e6d864f5, build.py
gives 687 bytes different in 51b850.

**Try:** count what you add ahead of each key: a for "BUSTED" (above ProcessArrestCamOne, line 2569), g for gHCM (above its extern), t for
BirdyCam's static. Read the numbers with `il-dump.py src/Game/Core/Camera.cpp`, or with the `constant ... refs=0` lines
of a logging compile. Then pick a DWARF-backed set whose sums land in every window. On main 0b438ac86 gHCM is 1 and the
static 57, so the constraints are:
- g mod 64 in {63, 0, 1} or 6-18;
- t mod 64 in 37-69 or -27 to 5;
- a at most 12.

The four leads alone (a = 3, g = 4) fail at gHCM. With libGTASA's other unused declarations of the file, they all fit:
- bTimeExpired before IsTimeToExit's switch (DWARF 18858, a row at column 54 on its line) and Process_M16_1stPerson's
  `bool bZoomOut = CPad::GetPad(0)->SniperZoomOut();` (5967) give g = 6. That puts gHCM at 7: #3593's PostEffects.h
  took one symbol ahead of every Camera key.
- Process_1rstPersonPedOnPC's DWARF block (MaxHorizontalAngle to colPoint, 5002-5016, with the location lists'
  `AlphaStep = 0.015f` stores; the statics DontLookThroughWorldFixer and FailedTestTwelveFramesAgo; TempTorsoVec and
  TorsoLength) counts 21.
- LookBehind's statics gLookBackZModColModSource and Target count 4.
- StartTransition's `bool MatrixWouldCauseCrash = false; bool infront = false;` (const 0, one lexical block) count 2.
- HandleCameraMotionForDucking's `bool bPedIsMoving = ...;` (16708, a row at column 60 on its line) counts 1.
- Process_FollowPed_SA's `bool bIsParachuting` (3295:40) comes after BirdyCam, so it moves no key.

With nol's 5 (#3587, re-measured here and moved into this change) that makes t = 39, so the static is at 32, and every
function of Camera.cpp matches. A top-of-file shift then keeps all four fragile functions from 0 to +10.
RotCamIfInFrontCar's bLookLeft/bLookRight (column 43) don't land: as locals ahead of the test, they call GetLookLeft and
GetLookRight before the GetLookBehind tests, and the function differs. Main's range is -2 to 0, and nol's locals alone
fail at 0.
LookBehind's TestTarget/TempSource stay out: they turn LookBehind's own code
([11-20-1313](2026-11-20-1313-unused-cvectors-number-a-functions-reference-temporaries-two-later-each.md)).

**So a payment between gHandShaker and the Birdy static breaks 51b850 (cam3, #3832).** BirdyCam needs gHandShaker's
shift to be no larger than `persistantLampPostPosBirdy`'s: the static must stay released after gHandShaker. A removal
lowers every key after it. One between gHandShaker (Camera.cpp:106) and the static (now :8126) lowers the static and
leaves gHandShaker where it was. cam3 measured Camera.cpp's unbacked `WellBufferMe` prototype (:927, +7; Android's
Camera.cpp defines the function with no prototype). Removing it moves gHCM by -7 only, and 51b850 then fails, 687
bytes, because the static's bucket falls below gHandShaker's (buckets 42/43, adjacent). A payment in that stretch has
to be paid back before the static, or made ahead of gHandShaker instead. It stays unpaid.
