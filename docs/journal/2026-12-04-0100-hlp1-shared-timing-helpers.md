# 2026-12-04: frame timing through the shared helpers (#4892, hlp1)

The third shared-helper part adds the timing section to Core/dma.h, the same as Android's
(Almamu/gtasa-android-matching#2909):
- EVERY_N_FRAMES(n) is `((CTimer::m_FrameCounter % (n)) == 0)`. It replaces 11 `(m_FrameCounter & 2^k-1) == 0`,
  `!(m_FrameCounter & 2^k-1)` and `% n == 0` tests. cl 13 gives an unsigned `% 2^k` the same `test` as the mask.
- FLASH_EVERY_N_FRAME(n) is the frame counter's bit worth n: on for n frames, then off for n. It replaces the HUD's,
  the front end's, the radar's and darkel's flashing tests (12 sites).
- SHOULD_FLASH(on, off) is Android's mobile HUD's `GetTimeInMilliseconds() % 350 > 150`. PC has none.

**Left written out:**
- The count-fragile units' tests. EVERY_N_FRAMES spells a `0` that `!(m_FrameCounter & 7)` doesn't have, and every
  literal is a symbol for cl 13.
- Tests against named masks (CARAI_..._FRAME_MASK and the like, already named).
- `% n` batch numbers and `(m_FrameCounter & 7) == k` phases.
- `& 1` work splitting (Explosion, fx), which isn't a flash.
