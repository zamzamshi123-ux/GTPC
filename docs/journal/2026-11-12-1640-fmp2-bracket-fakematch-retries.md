# 2026-11-12: bracket FAKEMATCH retries after #1988 (fmp2)

Issues #1831 #1692 #1855 #1873 #1985 #1766 #1622 #1188 #628 #732, one function at a time, with a header-level form
looked for first for the Magnitude ones (full build + matched-function fingerprint, helpers/fmp's hb loop).

- Vector.h's Magnitude now passes `(MagnitudeSqr())` to Sqrt (symptom 1640). Closes #1831 (pickups, Android's text) and
  #1692 (TestLineSphere: Android's fMagnitude, and `DotProduct(x, x)` for the two squared lengths); ApplyFriction
  (545980) matches; CEscalator::Update and ProcessBikeWheel take Android's text again. ImproveNearClip (#1855) goes
  from three brackets to one. New FAKEMATCH #2011 for DoDoomAiming and SetupSuspensionLines (one bracket each).
  Drafts: ProcessSphereTriangle keeps its five call brackets (134 instructions with them, 213 without); the Rope::Update
  and TwoPlayer_Separate_Cars drafts are best with theirs removed (70 and 6 bytes, as before).
- Closes #732: CCoronas::Render's sprite height through a local, `float SizeY = Size * ScaleY * FogEffect;` (Android's
  operand order; passed straight, cl multiplies the two locals first).
- #1766: ScanBigBuildingList only needs x's product bracketed (y takes Android's text). GetClockTime: `1000.0`, `==
  false`, if/else returns, a `RwUInt32` local, `time = time - ...` all 6-7 bytes.
- #1873: the three doppler arguments match through getters whose returns are bracketed (`return (m_Doppler);`), which
  only moves the brackets; Android's getter mix 65, all getters 72, casts/unary plus/`this->` 25.
- #1985: removing the redundant brackets round the hydraulics flag tests, `-(a * b)`: 9 bytes as before.
- #1188: every two-statement or reordered form (a local for the factor, the ratio scaled in place, `x + speed`,
  `m_speedBurst` as the sum) folds into `speed * (x + 1)`.
- #628: Android's sum is 3 bytes; the sum split over statements 5-7; extra valued locals don't move it.
- #1622: `((float)(screenWidth * 0.17343046f))` matches (it is the doubled bracket); a local for the icon's or ammo's x,
  a cast of screenWidth, `/ 2`, `HUD_X(23.5f)` don't.
- Helpers: `build/fmp2/` (hb2.py full build + fingerprint restoring edited files, ck.py scores changed functions,
  exediff2.py maps exe differences to rows, pg3.py skipping lone-call wraps), copied to
  `/home/owner/.cache/gtasa-pc/helpers/fmp2/`.
