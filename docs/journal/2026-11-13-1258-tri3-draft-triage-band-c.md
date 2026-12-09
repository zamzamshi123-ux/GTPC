# 2026-11-13: tri3: back-end triage of nine far-off drafts, and CAESoundManager::Service 578 -> 60

**Done.** Nine drafts from nearmiss/abs-gaps2.txt (the band ran out at 89 after dropping matched drafts, triage.txt's
rows and drafts claimed in the last six hours) classified by the stage that decides their first difference; each has a
`Triage (tri3, ...)` line at the top of its comment and a row in nearmiss/triage.txt. Two moved:
- `CAESoundManager::Service` (4f0000, never worked before): 578 normalised differing instructions to 60, 1490 bytes to
  815, now the original's length within a byte with its frame, slots and blocks. Each step was a source form read off
  the original: Android's getters for PlaySound's flag word written as `* n` (docs/symptoms, this time), `&&` for its
  last bit (the original's branches), the float getters' returns bracketed as AESoundManager.h already does for
  GetDoppler (the original copies each float argument through the x87), the j test turned round so the cheap arm comes
  first, pTempSound set inside the in-use test (the original addresses the sound from `this + n * 0x74`), and one
  m_TimeLastCalled store per pause arm.
- `CAEScriptAudioEntity::ProcessMissionAudioEvent` (4eccf0): the AreSounds...(AndPhysical) calls pass Event, as the
  original pushes edi there (4947 bytes to 4108).
- `CAutomobile::PreRender` reads DOZER_COL_ANGLEMULT at ch17's site (no instruction change).

**Left.** Service: TimeNow's two live ranges take eax/ecx the other way round (allocator priorities 24 and 15), one int
multiply's operand order (C2 temporary pointer hashes) and three `mov al, [m]; test al, 10h` where the original tests
memory. The other seven are far off and their notes say what decides them (two inline, colour, region, slots, xjump,
source).

**Inliner.** PlayBackThisFrameInterpolation's ScaleAll scores weighted=111 at an estimated frequency of 1.5e7 against
4.2e7 at the first case's sites; moving its case to the top of the switch doesn't change it, so a switch case's
frequency doesn't depend on its position in the source.

**Pins.** AESoundManager.h's GetRelativeFrequency, GetRelativePlaybackFrequency and GetListenerVolume now return their
member in brackets; every matched function still matches (build.py, try-func --all).
