# 2026-12-04: the HUD's player-info layout in the shared helpers (#4892, hlp1)

The last shared-helper part moves hud.h's player-info layout floats (HUD_CLOCK_Y, HUD_ARMOUR_Y and the rest, all with
real names unknown) to Core/dma.h's shared helpers as HUD_PLAYERINFO_*, the report's prefix, the same as Android's
section (Almamu/gtasa-android-matching#2909). That's 29 names and their 59 uses in hud.cpp and darkel.cpp.

Each bar's place below the one above is written as the report spells it, with brackets the report's didn't have:
- `HUD_PLAYERINFO_BREATH_Y (HUD_PLAYERINFO_ARMOUR_Y + HUD_PLAYERINFO_BAR_HEIGHT + 5.0f)`: player 1's armour-to-breath
  gap is 5 (48 + 9 + 5 = 62).
- HEALTH_Y adds 6 to BREATH_Y (77).
- Player 2's breath and health add 6 each (164, 179, 194).

cl 13 folds the sums, so the bytes are the same: hud.cpp isn't count-fragile, and every window holds.

Staying in hud.h, since they aren't layout: HUD_NUM_WANTED_STARS, HUD_WANTED_FLASH_TIME, HUD_HEALTH_FLASH_LEVEL,
HUD_BREATH_LINGER_TIME, HUD_MAX_AMMO_SHOWN, the fade timings and the HUD_FLASH_* items. The weapon icon's
`screenWidth * 0.17343046f` stays as it is: it's a fraction of the screen's width, not a 640-wide unit.
