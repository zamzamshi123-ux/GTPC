# An inline getter's shape or a member's type doesn't give trt's backed forms PC's bytes

Family: calls

**Symptom:** a FAKEMATCH function whose backed text (Android's, as libGTASA's rows and DWARF have it) is a few bytes off
in its scheduling, its integer registers, a stack slot or an `lea`'s base, and the text itself can't change. So you
look at what the original's headers could have had: an inline getter's return bracketed (crY's lever: two
AESoundManager.h float getters gave `CAESound::CalculateVolume` its bytes), `const` on it, a `const` parameter, or a
member's type. crZ (2026-11-22) took 19 of trt's backed-form variants for the scheduling, register, slot and SIB groups
(#2329 both jets, #1766 GetIsLineOfSightClear/ProcessLineOfSight and GeneratePedCreationCoors, #2302, #2504a, #2055,
#2387's fx, mat, atm and pga sites, #2397's ParseToken, #2335, #2625's CanIKReachThisTarget, #2390, #2264, #2012, #3091,
#2011). It listed each one's inlined callees from a logging compile (two levels), and for every one-line class inline
among them compiled the variant with that one definition changed: return bracketed, outer bracket dropped, `const`
added or removed, a `const T` parameter made plain. That was 157 variants, 115 of which compiled. None matched. 112
left the target's difference byte for byte as it was. The others: `CTimer::GetTimeStepInSeconds` bracketed or
unbracketed (FxEmitterBP_c::Render 81 to 99 or 84 bytes), and `CVector::Magnitude`'s return bracketed (DoDoomAiming
48 to 35 bytes, the same first difference). Three type levers fared the same: `m_numTris` as `int16` (SetBreakInfo 4
to 5 bytes), `ThisAccel`/`ThisBrake` as `UInt16` (ProcessPlayerJet 14 to 18) and `m_nFlags` as `uint32`
(CanIKReachThisTarget, unchanged). Most of these sites have no inline call in the expression the tag changes
(`(float)vp.ThisAccel`, `vecEnd.y - vecStart.y`, `pHitCar->pHandling->fMass`, `TestDist * TestDist`), so nothing
in a header reaches them.

**Try:** a header getter's form is a lever only where the getter is inlined into the operation that differs and
returns a float that becomes a paren node (crY's CalculateVolume). For the tags above the missing piece is in the
function's own text. Check the expression for an inlined float getter before spending compiles on headers. Kit:
`~/.cache/gtasa-pc/research/crZ/` (`bin/gvar.py` = a header inline's variants, `bin/gsw.py` = a function's inlined callees from a log,
`spec/gspec.py`, `gsweep.txt`, `bin/cmpres.py` = same/changed against the variant's base).
