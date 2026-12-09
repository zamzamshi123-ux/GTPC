# FAKEMATCH cleanups, fm11's first batch

## Done

- #884: SniperZoomIn and SniperZoomOut return `(a || b) ? TRUE : FALSE`, the int constants that set all of `eax`, as
  `CStreaming::IsVeryBusy` and skeleton.cpp do, in place of an `(Int32)` cast. The file's separate identical cases stay,
  without a tag: the binary's jump tables have an entry per mode, as in `CFont::SetScaleLang`.
- #578: with `GetTimeStepInSeconds()`'s return in parentheses (docs/symptoms/2026-11-11-1435), `GetTimeElapsedInMilliseconds`
  is `GetTimeStepInSeconds() * 1000.0f` and keeps both multiplications; CTaskSimpleIKChain::ProcessPed takes Android's
  `(int32)(CTimer::GetTimeStepInSeconds() * 1000.0f)`, and CCam::Process_FlyBy Android's
  `GetTimeStepInSecondsNonClipped() * 1000.0f` without its local.
- #875: `DEGTORAD(-(...))` in CPostEffects::Fog (docs/symptoms/2026-11-11-1628).

## Left

- #804 and #949: tried and commented on.
