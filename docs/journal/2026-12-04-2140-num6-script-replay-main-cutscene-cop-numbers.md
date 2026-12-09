# 2026-12-04: (num6) script.cpp's, replay.cpp's, Main.cpp's, cutscenecamera.cpp's and CopPed.cpp's numbers (#4452)

The last files of num5's named list; none had a #4452 note.

## Done

- script.cpp: AEScriptAudioEntity.h's `NUM_MISSION_AUDIO_SLOTS` for the mission cleanup's loop (through AudioEngine.h,
  already included); a line for the ten special characters' slots; a comment after the includes for the cleanup's
  defaults, the 4-byte script variables, the intro colours and the one-off tuning.
- replay.cpp: specialfx.h's `MAX_NUM_BULLET_TRACES` for the two bullet trace loops; a comment for the blend deltas,
  the colour, the camera rows and the debug sum (the last two explained at their loops and FAKEMATCH).
- cutscenecamera.cpp: a comment under the DWARF's NO_OF_ELEMENTS_IN_*_PATH for the offsets into a path's points
  (position, control points, value), the seconds and the Bezier's 3.0f.
- Main.cpp: a comment under its defines for PI / 360.0f, the z buffer's unit, full alpha, the horizon band, the
  motion blur and the version.
- CopPed.cpp: a comment for each cop type's tuning (ammo, shoot rate, accuracy, armour) and the timers.

## Decided

- Existing names only, no new includes. Same bytes. Android writes every value left bare as a literal too.

`tools/bare-literals.py --per-file`: script.cpp 45 → 44, replay.cpp 44 → 42; cutscenecamera.cpp 42, Main.cpp 41 and
CopPed.cpp 36 are covered by block comments, which the scan doesn't see.
