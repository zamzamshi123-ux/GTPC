# 2026-12-03: CHud::Initialise's loop bound is HUD_END (#4891, hlp1)

A community member's report: `CHud::Initialise` (Init_overlay.cpp) loaded its sprites with `Counter < 6`, where 6 is
`HUD_END`, the end of hud.h's sprite enum that sizes `CHud::Sprites` and bounds hud.cpp's own loop. Init_overlay.cpp
already includes hud.h, so the loop now says `HUD_END`. The constant is the same, so the bytes are too: build.py
matches, try-func.py --all has 0 failed and every count window holds. Android's matching change is
Almamu/gtasa-android-matching#2908.
