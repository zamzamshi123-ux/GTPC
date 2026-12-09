# 2026-11-11: CPostEffects::Render matches

**Done.**

- PostEffects.cpp (#40): `CPostEffects::Render` (7046e0, 3344 bytes) matches, from Android's with PC's differences read
  off the asm: the colours are `RwRGBA`s filled field by field, clamped with `MAX(MIN(x, 255.0f), 0.0f)` twice as
  Android's are; the rain grain, gated on no cull zone, no water, area 0 and the camera at most 900 high; `m_bGrainEnable`'s
  grain; the radiosity `if` the other way round; and the photo code split into a menu test and then the
  `done_wait_one_frame` test, with `CSpecialFX`'s snapshot where Android calls `TriggerCameraFlash`. The 31 statics it
  reads and `SpeedFXManualSpeedForThisFrame` are declared in PostEffects.h, and TimeCycle.h gains `GetPostFx1Alpha`, `GetPostFx2Alpha` and
  `GetHighLightMinIntensity`.
- asm: `setBlurLevel`, `blurLevel` and `forceBlur` got Android's names as second labels, and the two infrared colours'
  labels were swapped to the data they hold ([symptom](../decompiling.md#what-the-code-does-game)).

**Learned.**

- TimeCycle.h's three getters flip `CStreaming::ReadIniFile` (5bccd0, 4 bytes at 5bce21), as `GetWaterAlpha` did in
  #1600. Render matches with them or with the members read directly.

**Next.** The pad-count screen of the drafts, and whatever it turns up.
