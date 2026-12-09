# 2026-11-30: (mgc) magic numbers: the HUD (#4491, part of #4452)

## Done

- `FrontEnd/hud.h` gains `#define`s for the HUD items' places and sizes on the 640 x 448 screen:
  - the clock, the money, health, armour and breath, the weapon icon and its ammo count, and the second player's
    rows;
  - the bars' widths and height, and the wanted stars' place, spacing, scale and count;
  - the timings: the wanted stars' flash, the breath bar's linger, and DrawFadeState's fade-in, show and fade-out;
  - the low-health flash level and the largest ammo count shown.
- `hud.cpp` uses them in PrintArmourForPlayer, PrintBreathForPlayer, PrintHealthForPlayer, DrawWeaponAmmo,
  DrawWeaponIcon, DrawWanted, DrawFadeState and DrawPlayerInfo (65 sites).

## Learned

- DrawFadeState mixes `fadeTimer > 1000.0f` and `fadeTimer = 1000` on an int. One float define,
  `HUD_FADE_TIME 1000.0f`, covers both: assigning the constant to the int converts at compile time, so the bytes are
  the same. DrawWeaponAmmo's `9999.0f` is written `(float)HUD_MAX_AMMO_SHOWN` for the same reason: an int argument
  would pick another `CMaths::Min`.
- None of the names are known. Android's HUD is the touch widgets', so every name is ours, marked
  `// real name unknown`.

## Next

- The messages (help box, subtitles, big messages, mission timers), DrawVitalStats and DrawCrossHairs still have
  their literals.
