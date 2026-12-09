# 2026-11-30: (mfe) magic numbers: the front-end menus (#4523, part of #4452)

## Done

- `Menus.h`: `NUM_MENU_ENTRIES`, `MENU_TEXT_KEY_LENGTH`, the entries' alignment (`MENU_ALIGN_LEFT` / `RIGHT` /
  `CENTRE`), and Android's `SCR_REDEFINE_CHOICE` (aScreens's entry 37, which the enum skipped with `= 38`). The menu
  table in `Menus.cpp` uses them.
- `Frontend.h`: 95 defines for CMenuManager's literals:
  - the menus' layout (title, subtitle, entry start and spacing, arrow gap, value margin) and the sliders';
  - the settings' ranges, steps and defaults (brightness and its gamma scale, volumes, draw distance, mouse speed);
  - `m_ControlMethod`'s and `m_field24`'s (radar mode) values, `FRONTEND_NONE` (-99) and `SCREEN_GO_BACK` (-2);
  - the stats screen's scroll and fades, the brief screen's count and arrows' blink;
  - the frontend map: its centre, scales, zoom steps, window, border, cursor and pad movement, legend groups;
  - the warning screens' times and the four frontend TXDs' streaming sizes.
- `Frontend.cpp` uses them, plus existing names: Radar.h's `RADAR_NUM_TILES`, `RADAR_MAP_HALF_WIDTH`,
  `MAP_LIMIT_HALF_SIZE` (the small map's half size, 140) and `MAP_ZONES_REVEALED_FOR_ALL_BLIPS`; `eRadioStations`;
  the user track scan's `USER_TRACKS_SCAN_*`; `MENU_TYPE_STANDARD`; winnt.h's `LANG_ENGLISH` for `OS_Language`.
- `menusystem.h` / `MenuSystem.cpp`: the menus' counts and sizes, `MENU_NONE` (-99, also what m_field30 holds with no
  menu open), the standard menu's drawing and the car colour grid's.
- `loadingscreen.h` / `loadingscreen.cpp`: the splash counts, the chunk count, splash and fade times, the bar's place
  and the PC title's fade frames.

## Learned

- A define only changes the tokens, so every unit kept its bytes, PrintMap's late-temp count included. Where a float
  literal became an int define (`(NEW_MAP_SCALE / 6.0f)` as `/ (RADAR_NUM_TILES / 2)`, `+ 140.0f` as
  `+ MAP_LIMIT_HALF_SIZE`, `* 7.0f` as `* MAP_SCROLL_STEP`), the constant converts at compile time. Divisions by
  the volume are `/ (float)VOLUME_MAX`, as `/ 64` would divide ints.
- `SCR_REDEFINE_CHOICE` is a new enumerator, so a new symbol, but Menus.h is read only by Frontend.cpp,
  Frontend_PC.cpp and Menus.cpp, none of them count-fragile.
- DisplaySlider's local `SLIDER_BAR_WIDTH` is a variable name, so the slider segment's define is
  `SLIDER_SEGMENT_WIDTH`.

## Next

- Frontend_PC.cpp (settings file, redefine screen, helper text) in the next PR under #4523.
- Left: one-off drawing coordinates (the background boxes, the mouse pointer and its shadow, the scan bar, the map's
  legend window and border rects, the brief's arrows, DrawWindow and MessageScreen); the colours (`CRGBA(172, 203,
  241)` is HUD_COLOUR_LIGHTBLUE's value, `74, 90, 107` HUD_COLOUR_DARKBLUE_FRONTEND's, but naming them would change
  the code); the 640 / 448 screen size (skeleton.h); zones.h's 10 x 10 grid (`ZonesVisited`), VehicleModelInfo's 128
  colours and messages.h's 20 briefs, whose owners' headers have no defines yet.
