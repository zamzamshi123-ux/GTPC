# 2026-12-04: (num4) the camera's numbers named (#4452)

Camera.cpp had the most counted literals left. Nearly all of them are tuning floats, which #4974-#4978's comment at
the top of the file already covers. This PR takes the integers: table sizes, cycle lengths, ids and masks.

## Done

- `Camera.h`: `NUM_FRUSTUM_PLANES` (the five frustum arrays, and TransformVectors' counts and loops in
  CalculateDerivedValues) and `NUM_VEHICLE_CAM_TWEAKS` (m_VehicleTweaks), both invented. They're `#define`s, not more
  enumerators: Camera.h is in count-fragile units.
- Camera.cpp, invented: `NUM_HAND_SHAKERS` (gHandShaker), `NUM_DW_CINEY_CAMS` (gbExitCam, one per shot from MOVIECAM20
  to MOVIECAMPLANE3), `NUM_CAMS_CAR` and `NUM_CAMS_TRAIN` (the cinema cycles' lengths, after Android's `NUM_CAMS_HELI`
  and `NUM_CAMS_PLANE` beside them) and `MAX_ARREST_CAMS_TO_TRY` (aTryArrestCamList).
- Existing names: `MODEL_RCGOBLIN` (the one vehicle camera tweak). Event 32, the camera mode change's sound, keeps its
  number with a comment naming `AUDIO_EVENT_FRONTEND_DISPLAY_INFO`: GameAudioEvents.h isn't included.

## Decided

- Comments in place of names: the hand shakers' settings (gHandShaker[1] to [5] set up in turn), the shake's three
  random nibbles centred on 7, the up vector's 0x20000 ms roll cycle, FindObjectsInRange's result size less one, the
  transitions' lengths per pair of modes, VecTrunc's 4 decimal places and the two-player camera's 21 tries.
- The fade thresholds, motion blur colours, frame counts and timers in single uses stay as Android writes them; the
  file's top comment covers the floats.
- `#define`s and existing enums only, no new includes. Same bytes.

`tools/bare-literals.py`: Camera.cpp 1095 → 1063 counted literals.
