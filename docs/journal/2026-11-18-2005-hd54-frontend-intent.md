# 2026-11-18: Game/FrontEnd states its intent (#3113)

**Done:** Game/FrontEnd's bare numbers that Android names became the names (#3113, part of #3105). Radar.cpp is most of
it: the blip sprites (`RADAR_SPRITE_*`, `MAX_RADAR_SPRITE_BLIPS`), blip colours (`BLIP_COLOUR_*`), blip heights,
airstrips, the clip edges of `LineRadarBoxCollision` (`CLIP_*`), the zone radar modes (`RADARMODE_*`), the tile count
(`RADAR_NUM_TILES`), the HUD colours, `AREA_MAIN_MAP` and `MAX_RADAR_SPRITE_BLIPS`. hud.cpp names the big-message rows,
the fade status, the entry-exit states and a frontend audio event; MenuSystem.cpp the menu types, font orientations and
frontend audio events; Frontend.cpp and Frontend_PC.cpp the radio stations and play modes.

**Learned:**
- Radar.h is read by PedGroup.cpp ahead of TaskBasic.h, so an enumerator more there moves AllocateDefaultTasks (5f8180).
  Android's `#define`s (`RADAR_NUM_TILES`, `BLIP_COLOUR_*`) went into Radar.h, which costs no symbol; its enums
  (sprites, blip heights, airstrips) and zones.h's `RADARMODE_*` are in Radar.cpp. `CLIP_*` is in Radar.cpp in Android
  too.
- messages.h is read by Camera.cpp (518500), so the big-message rows past `BIG_MESSAGE_TITLE` are a local enum in
  hud.cpp. Android has eight rows where this build has seven: Android's `BIG_MESSAGE_8` is drawn where this build draws
  row 6, so rows 6 and 7 and `NUM_BIG_MESSAGE_ROWS` stay numbers.
- Android's `MAX_RADAR_TRACES` is 250 against this build's 175 (`NUM_RADAR_TRACES`), so it isn't used.

**Decided:** names only from Android's text, each checked by value against our headers before it went in.
