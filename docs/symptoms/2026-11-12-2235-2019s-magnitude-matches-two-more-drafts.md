# #2019's bracketed Magnitude matches two more drafts

Folded into docs/decompiling.md#cvector-and-cplaceable on 2026-11-15.

Family: floats

**Symptom:** a `.Magnitude()` whose `fsqrt` the original schedules one instruction earlier than cl
(`CCarCtrl::PossiblyFireHSMissile` 429600, 2 off), or a draft where every other fix leaves 2 instructions round the
magnitude (`CVehicle::DoSunGlare` 6dd6f0).

**Try:** `CMaths::Sqrt((v.MagnitudeSqr()))`, Magnitude's body as PR #2019's Vector.h writes it: both match with it
(6dd6f0 together with `ToCamVector *= (2.0f / DistToCar);`), and both match with Android's plain `.Magnitude()` once
#2019's Vector.h is in. Until #2019 lands the written-out form is a FAKEMATCH (#2081).
