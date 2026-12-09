# A local whose range starts on a sum just before an inlined Sqrt is assigned the sum and then its root

Family: locals

**Symptom:** ours computes a distance as `float d = CMaths::Sqrt(<sum of squares>);`, and cl 13's bytes are right. In
libGTASA the local's first range starts one instruction before the inlined `Sqrt`, in the register that holds the sum,
and the inlined call's `call_line` is a line of its own after the sum's rows.

**Try:** assign the sum and then its root, `float d = <sum>;` and on the next line `d = CMaths::Sqrt(d);`. cl 13 gives
the same bytes. pvl2 (#3989) found two sites, and each list was re-read:

- `CCheckpoints::PlaceMarker` (722c40). `fCamRange` (DIE 4220) is D0 over [+0x66,+0x6a), the `vsqrt.f32 s18, s0` alone,
  so it holds the sum that the `vadd` on 4221:6 left in s0. Then it's D9 (s18, the root) over [+0x6a,+0x210). The
  inlined `CMaths::Sqrt` is called from 4222, after the sum's two lines (4220-4221). `dist` (4217) is the same: its one
  range, D0 over [+0x120,+0x128), starts after the sum's `vadd` (4232:7) and runs through the `vsqrt.f32 s0, s0` to the
  compare. `Sqrt` is called from 4233, the line after the sum (specialfx.cpp:2374-2376, 2386-2388).
- `C3dMarkers::PlaceMarker` (725120). `fCamRange` (3240) is D0 over [+0x4a,+0x4e), at the `vsqrt.f32 s24, s0`, and then
  mostly D12 (s24). `Sqrt` is called from 3242, after the sum on 3240-3241 (specialfx.cpp:1821-1823).

The splices of the landed text were exact (552/552 and 1892/1892 bytes), and the statements after them fall on
libGTASA's relative lines. The same scan's parameter rules are in
[11-23-2320](2026-11-23-2320-a-parameters-location-list-says-whether-the-original-reassigned-it-copied-it-or-only-reused-its-register.md).

**The same shape for any rescale (llx, #4013).** One short range right before the scaled value's range means the
local held the value first and was then rescaled in place. `CCarCtrl::SteerAICarWithPhysicsHeadingForTarget` (433280)
has `Speed` (9131) in D4 over [+0x274,+0x282) and in D3 from +0x282 (re-read): `Speed = SpeedVector.Magnitude();`
then `Speed *= 60.0f;` (carctrl.cpp:6813-6814), and the same in `SteerAICarTowardsPointInEscort` and
`SteerAICarWithPhysicsFollowPath_Racing` (carctrl.cpp:7105, 5993). In 433280 the rows on those lines now equal
libGTASA's. llx landed three more with the same bytes: `CCarGenerator::CheckIfWithinRangeOfAnyPlayers`' `Distance =
XDiff * XDiff + YDiff * YDiff;` then `Distance = CMaths::Sqrt(Distance);` (cargen.cpp:549),
`CTrain::FindPositionOnTrackFromCoors`' `DistAlongSegment /= Length * Length;` after its `DotProduct` (train.cpp:1119),
and `CAutomobile::GetCarRoll`'s `fRoll = CMaths::ATan2(...); fRoll = RADTODEG(fRoll);`, which is Android's text.
