# A row after the swapped expression bounds the right operand's room, a relational flip can change clang's bytes, and a large constant offset is a second statement or a chained assignment

Family: order

**Symptom:** a swap of a line's operands fits libGTASA's columns, but so does our order if one name is longer or the
spacing differs (opx's FIT-AMBIG lines), or the swap fits only at a large constant offset for the whole line.
[Pairing the rows by code offset](2026-11-24-0257-pair-a-lines-rows-by-code-offset-an-inversion-is-operand-order-and-an-operator-nearer-the-start-than-the-left-operands-shortest-spelling-puts-the-operands-the-other-way-round.md)
gives no inversion to settle it.

**Try:** find a second anchor on the same line or statement, one that rules out every length or spacing story. opx2
(#4037) landed 26 statements in 18 functions this way, all with the same bytes. The rows below were re-read:

- **Room after the expression.** A row after the swapped expression (the next `&&` or `||`, an operator after a call,
  a `for`'s `C++`) fixes how much text follows the left operand L. If libGTASA's distance from L's row to that row is
  shorter than L's tail, the operator and R with no spaces at all, R can't follow L, and no slack is needed.
  `CGangWars::PickStreamedInPedForThisGang` (443a20) has the `+` at 764:75 and the loop's `C++` at 764:88: 13 columns,
  exactly `+ Gang, 0); C`, so it's `GetNumPedsInGroup(POPCYCLE_TYPEGROUPS + Gang, 0)` (gangwars.cpp:411).
  `CEventAttractor::AffectsPed` (4af4b0) loads `m_pEffect` at 4689:20 and `m_type` at :38 and branches at the `&&`,
  :45, which leaves no room for `== QT_SHELTER` after the member: `QT_SHELTER == m_pEffect->attr.q.m_type &&`
  (Events.cpp:2773).
- **Sister lines with different right operands.** When one L gives offsets that equal len(R) - len(L) for two
  different R's the DWARF names, one spelling of L can't explain both. `CTrailer::ProcessControl` (6ced20) has +9 and
  +14 for `TRAILER_SUPPORT_EXTENSION_RATE` and `TRAILER_SUPPORT_WAIT_EXTENSION_RATE` (both DW_AT_const_value names), so
  the constant comes first (Trailer.cpp:82, 86). A row pattern identical to three sister statements counts the same:
  `CQuaternion::Set`'s last line now reads `- sz * sxcy` like the three above it (Quaternion.cpp:149-152).
- **A large constant offset is the line's structure.** `CMatrix::RotateX` (59b1e0) fit at +28 on every line, and +28
  is `tmp[0] = ca * yx - sa * zx; `: the original wrote two statements per line (402-405). The second statement's
  products are at 402:42 (`sa`) and 402:52 (`ca`), an inversion, so ours became `tmp[1] = sa * yx + ca * zx;`
  (Matrix.cpp:297-304, and RotateZ the same). `CBirds::CreateNumberOfBirds` (711ef0) fit at +16, and its line 1009
  stores `Speed` at :20 and `DesiredSpeed` at :42, with the `+` at :62 left of `RandomSpeed`'s conversion at :64. That
  is a chained assignment, `pBird->Speed = pBird->DesiredSpeed = FlightDir * (4.0f + RandomSpeed * 0.02f);`
  (birds.cpp:95, 102, 118).
- **A relational flip needs the byte check.** opx had read `CPointLights::AddLight`'s test as `(Range + 15.0f) *
  0.75f > Distance`. Under r15c that flip changes the bytes, as `vcmpe` takes its operands the other way round, so it
  was refuted. libGTASA's `*` sits 5 columns after `Distance < `, which leaves room only for a constant, and opx2 landed
  `Distance < 0.75f * (Range + 15.0f)` (PointLights.cpp:459) with one column left over. Never land a flip without the
  splice's byte check.

Two more classes came out clean. `A = B + A;` against `A += B;`: `UpdateBoatSound`'s line 9063 has the
`m_fEventVolume` load at :12 and the `vadd` at :9, which is `\tVolume += m_fEventVolume;` and not `\tVolume =
m_fEventVolume + Volume;` (load at :11). Two more `Volume` lines and `FindAngleToWeaveThroughTraffic`'s `Direction +=
OrientationDiff * 0.5f;` went the same way (AEVehicleAudioEntity.cpp:6598, 6796, 7463; carctrl.cpp:3039). And
`#define LANEWIDTH 5.4f` in Route.cpp became carctrl.h's `LANE_WIDTH` (a 10-character name puts every row at offset
0), with a `real name unknown` note, since a macro has no DWARF name. cl 13 gave the same bytes for every swap, the
compound assignments and the chained CVector assignment.

What doesn't fit: of opx's 557 lines whose inversion fits no single rewrite, 150 are multi-line statements, 83 are
`&&`/`||` chains where a later arm's branch row sits at the condition's start (codegen, not operand order), 55 have two
or more calls, and 209 are other shapes. The one-column FIT-AMBIG swaps that spacing explains stay as they are. The
leads are in `~/.cache/gtasa-pc/fm/opx2-result.txt`, and the kit (`amb.py`, `rows2.py`, `compound.py`) is
`~/.cache/gtasa-pc/fm/opx2/kit/`. lds24 (#4051) has since landed six of them (AEGlobalWeaponAudioEntity's `1.25f *
gfRocketFrequencyVariations[...]`, AEWeather's `20.0f *` before its Log10, Ped's `CurrentHeading` return, Wanted's
`MAX`, PostEffects' `fShiftTweak` and a TaskGoTo zero test).
