# One more declaration in Camera.h flips CCam::Process_1stPerson

Superseded by 2026-11-14-0544-*; the corrected rule was folded into docs/decompiling.md#things-that-look-like-bugs-and-arent on 2026-11-14.

Family: locals

**Symptom:** a change that adds one inline member to `CCamera` in Camera.h (Android's
`SetIgnoreFadingForMusic(bool) { m_bIgnoreFadingStuffForMusic = IgnoreTrueOrFalse; }`, for script6.cpp's copy at
4893b0) makes the build differ in 21 bytes from file offset 0x117f2a, inside `CCam::Process_1stPerson` (517ea0), which
has no pad. Placing the declaration next to `ProcessMusicFade` or at the end of the class, just before `CCamera()`, gave
the same 21 bytes, so it's the count of symbols ahead of Camera.cpp's own, not where in the class it goes.

**Try:** treat `Process_1stPerson` as count-fragile, like the pinned Camera.cpp functions: a Camera.h addition needs a
full build, and if this function flips the addition can't be merged without a pad for it. `tools/il-dump.py
src/Game/Core/Camera.cpp --function '?Process_1stPerson@CCam@@QAEXABVCVector@@MMM@Z'` lists what it refers to (its own
statics, `gbFirstPersonRunThisFrame` and `fBike1stPersonOffsetZ` are numbered after the headers). 4893b0 stays in asm
until then.
