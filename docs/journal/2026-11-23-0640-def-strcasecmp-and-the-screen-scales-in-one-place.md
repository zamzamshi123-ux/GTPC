# 2026-11-23: def, strcasecmp and the screen scales in one place (#3906)

The second part of #3906. The inventory is in 2026-11-23-0631-def-one-home-for-the-repeated-defines.md.

**Done:**
- `strcasecmp` -> General.h, as `stricmp`, the CRT's old name, next to CGeneral::faststricmp, which calls the same
  name. The seven files that defined it so are ColStore.cpp, gangwars.cpp, pickups.cpp, script3.cpp, script10.cpp,
  script11.cpp and script12.cpp, and all of them already read General.h. Android has no home for it: it's POSIX's,
  from <strings.h>.
- Frontend.cpp, PedIntelligence.cpp and Population.cpp defined it as `_stricmp`. That's the same function, but not the
  same link: the old name comes through OLDNAMES, and which name a file calls decides where LINK pulls stricmp.obj
  (#3752; only the original's files before AnimManager.cpp, the first direct reference, call the old name). So these
  three now call `_stricmp` by name, as AnimManager.cpp already does. Each file still calls the same symbol, and the
  config/aliases rows don't change.
- `HUD_X`/`HUD_Y` (hud.cpp, darkel.cpp, Main.cpp and Radar.cpp, all identical) and `SCREEN_SCALE_X`/`SCREEN_SCALE_Y`
  (PostEffects.cpp and Frontend.cpp) -> skeleton.h, after `extern RsGlobalType RsGlobal`, which they read. All six
  files already read skeleton.h. SCREEN_SCALE_Y has only one reader, PostEffects.cpp, but it moves with its pair.
- ColStore.cpp keeps `strncasecmp` (its only user). The other macros these files define stay where they are.

**Learned:** HUD_X and SCREEN_SCALE_X are the same value: `RsGlobal.screenWidth` is an RwInt32, and dividing it by
640.0f converts it whether or not the `(float)` is written. The names differ, though: HUD_X is ours, and SCREEN_SCALE_X
is Android's (its PostEffects.cpp, with another operand order). Merging them under Android's name would mean renaming
hud.cpp's 198 uses and Radar.cpp's 40. That's left to the maintainer, so both names are defined next to each other.
