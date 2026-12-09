# 2026-12-01: the loading screen's splash overrun fixed under a new GTA_FIXES switch (lx26, #4676)

**Done:**

- PC's own `CLoadingScreen::NewChunkLoaded` (590d00, read in the compact exe) has the bug mx6 found on arm64: every
  5 s (5.5 s for the title) it calls `DoPCScreenChange(false)` (590ac0), which increments `m_currDisplayedSplash` with
  no test, and nothing in 590d00 tests it either (`DisplayNextSplash` does, this path doesn't). PC doesn't wrap or
  clamp: a load longer than about 35 s draws `m_aSplashes[7]` and on, the statics after the array, as sprites. So it
  is a fix of PC's bug, not a port adaptation.
- The user's ruling (2026-12-01): such fixes go under a new define, `GTA_FIXES`, with the original in `#else`, so any
  non-matching build can turn them on or off. The fix keeps the last splash up until the load ends
  (`m_currDisplayedSplash < NUM_LOADING_SPLASHES - 1` before the timed change; mx6's form).
- The switch: CMake's `GTASA_FIXES` option in port/linux (on by default) defines `GTA_FIXES`; `build.py --nonmatching
  --fixes` and `link7.py --nonmatching --fixes` add `/DGTA_FIXES` to the non-matching build's compiles
  (`build.nonmatching_defines()`, also in the precompiled header's key), and `--fixes` without `--nonmatching` is
  refused, so no matching build (nor a draft compiled into one) ever has it; `modern.py --fixes` adds `-DGTA_FIXES`.
- docs/decompiling.md has a "Fixes (GTA_FIXES)" section listing each fix with its issue: this one and #4677's bank
  loader race (mx6, #4690), which moves from `GTA_PORT` to `GTA_FIXES` in its own pull request.
- Verified on the i386 Linux build (SDL's offscreen driver on the real GPU, sandboxed, null sound) with an artificially
  slow load: an uncommitted 700 ms sleep in each `NewChunkLoaded` (a delay in the CD stream's reads only stretched one
  stage of the load, so the splash moved past only a few times). The load took 98 s; with `GTASA_FIXES` on, the splash
  index went 0..6 by chunk 50 and stayed at 6 to chunk 140, the last splash on screen throughout (screenshots of frames
  4000-4650), then the fade to black and play. Built with `-DGTASA_FIXES=OFF` (PC's code), the same load reached
  splash 6 at chunk 49 and at chunk 57, the next 5 s change, crashed: SIGSEGV in `CSprite2d::Draw` from
  `CLoadingScreen::RenderSplash` ← `DisplayPCScreen` ← `DoPCScreenChange` ← `NewChunkLoaded` (`m_aSplashes[7]`).
- The matching builds don't define `GTA_FIXES`: build.py matches, both exes' sha256s as before.
