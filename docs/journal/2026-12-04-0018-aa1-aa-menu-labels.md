# 2026-12-04: the Antialiasing menu shows 8x, 16x and FXAA (aa1, #4941)

**Done**
- The user ruled on the port's labels after #4946: "we can set these values directly as they do not differ from
  language to language". The port's extra levels in Display Setup > Advanced > Antialiasing now show as "8x" and
  "16x", not "4" and "5". FXAA is an entry after them, "FXAA": the port's FXAA with no multisampling. PC's own entries
  (OFF, "1" to "3") are unchanged. All of it is under `GTA_PORT`, with no GXT keys.
- FXAA's level (`ANTIALIASING_FXAA_LEVEL`, 256) lives only in memory. gta_sa.set gets 1 there, so PC's exe reads it
  as no antialiasing. Applying a level writes settings.ini's `FXAA` (1 for FXAA, 0 for any other; Display Setup's
  defaults write 0). Loading gta_sa.set with level 1 and `FXAA=1` shows FXAA. render_null.cpp reads `FXAA` with each
  level and takes 256 as 1 sample.

**Checked** (the port with the scene hook, Vulkan on lavapipe, Xvfb, the menu driven through a test pad file)
- The cycle: OFF, 1, 2, 3, 8X, FXAA, OFF (the menu's font draws the x in capitals).
- Applying FXAA: the trace shows `antialiasing: FXAA on` with the back buffer at 1 sample. settings.ini has `FXAA=1`,
  and gta_sa.set has 1 at the level's byte (the earlier run's level-4 set has 4 there).
- Starting again with those two files: the entry shows FXAA and the trace shows `FXAA on`.
