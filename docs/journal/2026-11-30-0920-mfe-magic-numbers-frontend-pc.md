# 2026-11-30: (mfe) magic numbers: Frontend_PC.cpp (#4523, part of #4452)

## Done

- `Frontend.h` gains 22 defines for Frontend_PC.cpp:
  - the settings file's check bytes (`SETTINGS_CHECK1` to `3`) and the anti-aliasing's highest level;
  - the redefine screen: its list's top, line heights, the actions it lists (also the sizes of
    ControllerActionsAvailableOnFoot and InCar), the bindings' columns, the blink, and the list's -1 and -2 entries
    (`REDEFINE_NO_ACTION`, `REDEFINE_COMBO`);
  - the key repeat time, the mouse's hover height over an entry, and the helper text's place and fade.
- `Frontend_PC.cpp` uses them and the previous PR's (`CONTROL_METHOD_*`, `RADAR_MODE_*`, `SCREEN_GO_BACK`,
  `FRONTEND_NONE`, `NUM_MISSION_PACKS`, `NUM_STATS_CATEGORIES`, ...). SaveSettings and LoadSettings write and read each
  field with `sizeof` of it instead of 1 or 4, the version test is `>= SETTINGS_FILE_VERSION`, and the empty-file test
  compares `sizeof(TopLineEmptyFile) - 1` characters, as ControllerConfig.cpp's does.

## Learned

- `sizeof` gives the same constants: a field whose size wasn't the literal's would have changed the build, and it
  matched.

## Next

- Left in Frontend_PC.cpp: LoadSettings's 29-byte header read, the `m_PrefsRadioStation = 1` default (RadioStations.h
  isn't included there), the controls list's 44 entries (one more than `NUM_OF_CLASSIC_ACTIONS`), SaveStatsToFile's
  HTML, and one-off drawing coordinates and colours.
