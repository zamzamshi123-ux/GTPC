# 2026-12-04: (num1) the HUD's leftover numbers named (#4452)

The user asked to look into the bare numbers #4452's 24 sub-issues left. This is the first area.

## Done

- `tools/bare-literals.py` counts the bare literals left in `src/` by #4452's categories (array sizes, loop bounds,
  case labels, masks, ids, timers, screen coordinates, colours, file sizes, tuning floats), per directory or file. The
  inventory it gave on 2355d612c is on #4452: 20,828 in src/Game (791 of them the scripts' positional
  `ScriptParams[n]`, which it now leaves out), 1,283 in src/RenderWare.
- `FrontEnd/hud.h` names what #4491 left in hud.cpp: the message buffers' length, DrawVitalStats' window, the trip skip
  icon, DrawRadar's aviation square, altimeter and disc border, the zone and vehicle names' scale and show time, the
  mission timers and counters, the help box and the stat update's box, the subtitles, the big messages (mission
  complete, wasted, title, odd-job messages and BIG_MESSAGE_6's slide) and the crosshairs' sizes. All invented, marked
  `real name unknown`: Android's HUD is the touch widgets' and its hud.cpp writes the same literals.
- hud.cpp also uses names already in main where it's the same quantity: `MAX_MESSAGE_LENGTH` (messages.h) for the
  400-character messages, `STAT_CAPPED_MAX` for the stats' 1000, Stats.h's `STAT_TIMELIMIT_PISTOL_SKILL`,
  `STAT_INC_PISTOL_SKILL` and `GANG_MEMBER_COUNT` (336), `WEAPONSLOT_TYPE_MELEE`, `NUM_INTRO_TEXT_LINES`,
  `FRONTEND_NONE`, Frontend.h's `RADAR_MODE_*`, Radar.h's `RADAR_TOP_FROM_BOTTOM`/`RADAR_HEIGHT` (the zone and vehicle
  names sit on the radar's bottom and top edges, the trip skip icon above it), dma.h's `HUD_PLAYERINFO_RIGHT_MARGIN`
  (the names and timers share the clock's right edge) and `HUD_FADE_TIME` (the names fade as DrawFadeState's items do).
- `Peds/PlayerPed.h` gets `PLAYER_MIN_WEAPON_RADIUS_ON_SCREEN` (0.2f), GetWeaponRadiusOnScreen's floor, which
  DrawCrossHairs tests for.

hud.cpp goes from 589 counted literals to 244, and every one left is in a class its comment above `textBoxWidth` lists.

## Decided

- Left bare, with a comment: CRGBA's components and 255 as full alpha; the sizes passed to `CFont::SetEdge` and
  `SetDropShadowPosition` and the periods passed to `FLASH_EVERY_N_FRAME`, which the calls name; percentages and
  second/millisecond conversions; `RenderOneXLUSprite`'s depth arguments; `GetYPosBasedOnHealth`'s per-caller
  adjusters; the vital stats' skill rounding (999, 0.1f, 0.001f), as Android's WidgetVitalStats writes it; the wanted
  stars' dimming and outline; BIG_MESSAGE_6's easing divisors.
- DrawHelpText's `(150 + nWideScreenOffset - textBoxYOffset)` keeps its int 150, with a comment: `HUD_HELP_BOX_Y_OFFSET`
  is a float, and the original adds the int to the byte offset first.
- hud.h's own declarations keep `[400]` and `[7]` with a comment: MAX_MESSAGE_LENGTH and NUM_BIG_MESSAGE_ROWS are
  messages.h's, which hud.h doesn't include, and a new include moves the counts.
- A float name assigned to an int timer (`m_ZoneFadeTimer = HUD_FADE_TIME`) converts at compile time, as #4491 found,
  so the bytes stay the same.

## Next

- The other areas in the inventory, one PR each.
