# 2026-11-13: header forms kept "for a draft" or "because X breaks", re-tested (hdrbr)

After #2309 matched ProcessSphereTriangle by dropping a Vector.h bracket that had only been kept for a draft, every header
(and .cpp inline helper) form whose comment justifies it by a draft, a match or a breakage was re-tested on current main
with the full `build.py`, `try-func.py --all` and a `/DNONMATCHING` scan of all 127 game drafts (none newly matched in
any variant).

**Done**
- `CTaskComplexBeInGroup::Clone` / `GetTaskType` are inline in TaskBasic.h again, as Android has them (part of the #1157
  workaround). Everything still matches. Headroom after the change: EventHandler 4c2610 27 up / 27 down (unchanged, the
  `"CompPotPedCollResp"` literal is still at 27), train 6f8170 54 / 8, PedGroup 5f8180 still matches at its pad (it only
  ever matches in one bucket). Camera.cpp doesn't include TaskBasic.h.

**Kept, with their comments corrected** (the drafts they were kept for are matched now, and need them):
- Clock.h `GetMinutesSinceMidnight`'s `(seconds / 60.0f)`: CTimeCycle::CalcColoursForPoint (5603d0) is 9 bytes off
  without it, also in Android's order (minutes first).
- Vector2D.h `DotProduct`'s bracketed sum: CTaskComplexPartner::CreateNextSubTask (683ad0) is 12 bytes off without it.
- fxManager.h `FX_RAND_SIGNED`'s bracketed product: CreateParticle (4a2580) and FxInfoGroundCollide_c::GetValue (4a7100)
  are 33 bytes off with Android's `(rand() % 10000) * 0.0002f - 1.0f`.
- CompressedFloat.h `DecompressTranslationFloat8`'s `(i / 8.0f)`: no matched function needs either form, but the draft
  sub_5d8590 is 33 normalised instructions off with it and 41 without.

**Rejected**
- The rest of #1157 (TaskCar.h's CTaskComplexStealCar Clone/GetTaskType, TaskAttack.h's four GetTaskType): 4c2610 no
  longer minds them, but Camera.cpp includes both headers. TaskCar.h's two bodies alone break Process_DW_HeliChaseCam
  51a740 (4 bytes, file offset 0x119f70); TaskAttack.h's four break 51a740 and PedGroup 5f8180 (13 bytes). Camera.cpp's
  room now (N declarations ahead of its includes): 518500 up 32 / down 10, 51b120 up 17 / down 25, 51a740 matches at
  0-7, 18-25, 52-54, 59-64 (up 7 / down 5). With all six bodies the three functions share only N = 54-55, so it would
  need about 10 symbols freed in Camera.cpp's headers (e.g. three reserve getters, #2109).
- #1985 (Automobile.cpp's DotProductUnbracketed): ProcessSuspension (6afb10) still differs with the bracketed DotProduct.
- #973 not retried: fm973's last comment (2026-11-12) shows it isn't count-driven.
- Vector.h's DotProduct/Magnitude brackets and AESoundManager.h's bracketed returns are justified by matched functions,
  not drafts, and weren't changed.

**Next:** finish #1157 by buying back ~10 symbols in a header Camera.cpp includes (invented getters to Android's calls),
then inline the TaskCar.h/TaskAttack.h bodies; re-tune PedGroup's pad if TaskAttack.h's move it.
