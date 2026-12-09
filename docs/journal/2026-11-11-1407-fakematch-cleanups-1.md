# FAKEMATCH cleanups, first batch

## Done

- #662: the four update loops of `FrameUpdateCallBackNonSkinned`, `...CompressedNonSkinned` and
  `...WithVelocityExtractionNonSkinned` are plain `while (*pp) { ...; pp++; }` loops, which keep `CQuaternion::Normalise`
  out of line as the `if` + `do` form did (the `while` symptom of #335).
- #391: `CDraw::CalculateAspectRatio`'s flags are named, `FrontEndMenuManager.m_PrefsUseWideScreen` (ba6793) and
  `TheCamera.m_WideScreenOn` (b6f065). The identical arms stay: the unused load only comes from them, as in
  `CCamera::AvoidTheGeometry`, which isn't marked.
- #740, #755 (GetLookAtOffset): stores in reverse order are chained assignments.
- #755 (MoveBonesToTarget), #834, and the last test of #713: negated float tests before an exit are positive tests with
  the rest nested inside, in a new symptom file.
- #833, #848: a bool result through `if (...) return true; return false;`, as decompiling.md already says.

## Left

- #658 matches as `0.5f * (Details.ScaleY * 32.0f) + Details.ScaleY * 2.0f`, but that change to font.h flips
  `CStats::FindCriminalRatingString` (Stats.cpp's pad, #1259), so it goes in a pull request of its own.
- #492, #578, #713's bHit, #778, #788: tried and commented on, still open.
