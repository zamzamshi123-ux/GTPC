# A constructor costs a call only outside its own unit, and config/matched's constructor rows include header-inline copies

Family: locals

**Symptom:** you're applying
[11-22-1800](2026-11-22-1800-pcs-bytes-rule-a-dwarf-local-out-only-when-cl-13-would-keep-it-at-every-place-its-scope-allows.md)
to a DWARF local our text lacks. The rule says PC's bytes rule the local out only when declaring it costs a call that
PC's function doesn't make. So you need to know whether this local's constructor is a call in this function.
config/matched has 2315 `??0`/`??1`/`??_G` rows for 832 classes, which reads as if every one of those types costs a
call.

**Try:** decide from where the constructor is defined, overload by overload and unit by unit (ool, #3846, after
aud25's #3837):

- **The rows include COMDAT copies.** cl 13 writes a copy of a header-inline constructor into some object, and
  config/matched lists that copy like any other function. `CRGBA::CRGBA()` (463360) is in script.cpp's rows,
  `CRGBA::~CRGBA` (43ce70) in AERadioTrackManager.cpp's, `CMatrix::CMatrix()` (411a60) in Collision.cpp's, and
  `CVector::CVector()` (404350) in IplStore.cpp's. A plain local of these types is inlined everywhere, so it costs
  no call. Go by the `.cpp` definitions instead: ool's `src-ool.tsv` lists 1017 of them, for 527 classes.
- **Each overload is separate.** CRGBA's default constructor is inline (`CRGBA() {}`, color.h:11), and only the
  four-argument one is out of line (color.cpp:5, 7170c0). A DWARF `CRGBA x;` followed by stores to its members is
  byte-neutral. Only `CRGBA x(r, g, b, a)` is ruled out by a missing call to 7170c0.
- **"Out of line" holds only in other units.** cl 13 inlines a `.cpp`-defined constructor in the unit that defines
  it. `CMouseControllerState::CMouseControllerState` (53f220) is defined at Pad.cpp:228, and Pad.cpp's
  `CMousePointerStateHelper::GetMouseSetUp` (53f2d0, Pad.cpp:260) makes no call to it: its stores are at
  53f2e0..53f304. A plain function works the same way. `CPad::EditCodesForControls` (541490) makes no call to
  `GetPad`, which Pad.cpp defines (Pad.cpp:560). So aud25 gave its RV note another reason, the movzx per key that
  `GetKeyJustDown(char)` costs (Pad.cpp:1808). The CRGBA rule holds everywhere but color.cpp.
- **Scan by type, not just by name.** A scan that only compared names missed five locals that libGTASA declares as
  `CRGBA`, where ours has an `RwRGBA` of the same name. ool noted them: jpeg.cpp:170 (`rgb`),
  CustomRoadsignMgr.cpp:222 (`matColor`), PostEffects.cpp:598 (`col`, `col2`), RealTimeShadow.cpp:186 and 223
  (`bgColor`, both overloads) and specialfx.cpp:2586 (`ClearColor`). It also noted locals of an out-of-line type that
  our text lacks altogether: Main.cpp:243 (`clearColor`), Automobile.cpp:6586 (CAutomobile::ProcessBuoyancy),
  Explosion.cpp:275 (AddExplosion) and Bike.cpp:2460 (ProcessControlInputs' two CEventKnockOffBike events, with no call
  to 4afcf0). It noted one more in Bike.cpp:720, where `CBike::DamageKnockOffRider` (6b5a10) calls 4afcf0 twice
  (6b5e47 and 6b5ec8). Those two calls are our two events, and the DWARF's third event (782) has none.

Check the other direction too: ours declares an out-of-line-constructor local that the DWARF lacks. ool found every
such local making its call: Render2dStuff's `black`, ProcessPlayerWeapon's `CEventGunAimedAt` (4b0700),
and CPlane::OpenDoor's matrix (59c050/59acd0). ool's scanner gave two kinds of false positive. In FileLoader the
"locals" were members of a local struct (CColModelFile). The other was a mispaired overload: nol6's map pairs the
CVector operator+ (40fe30) with libGTASA's CMatrix one. Kit and tables: `~/.cache/gtasa-pc/fm/ool/` (`kit/oolscan.py`,
`kit/oolmis.py`, `src-ool.tsv`, `matched-ctordtor.tsv`, `ool-analysis.tsv`).
