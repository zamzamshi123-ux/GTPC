# 2026-12-04: (num6) int notes for thirteen files with only the float note (#4452)

num1's #4974-#4978 gave 83 tuning-heavy files a note for their bare floats; 77 still had none for their ints. This
adds one, under num1's, to thirteen of them: glass.cpp, pickups.cpp, RealTimeShadow.cpp, birds.cpp, fluff.cpp,
BreakObject.cpp, AERadioTrackManager.cpp, Shadows.cpp, weather.cpp, Heli.cpp, boat.cpp, World.cpp and
WeaponEffects.cpp. Each says what the ints left bare are (patterns' layouts, render buffer sizes, timers, random
chances, colours) and that Android writes them as literals too.

## Decided

- Comments only. Same bytes.

`tools/bare-literals.py --per-file`: unchanged (the scan doesn't see block comments).
