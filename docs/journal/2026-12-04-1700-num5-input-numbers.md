# 2026-12-04: (num5) Pad.cpp's and event.cpp's numbers (#4452)

## Done

- win/event.cpp: Pad.h's `PAD_BUTTON_DOWN` for the 62 key and button states set to 255 (pressed) by the keyboard
  and pad handlers.
- Pad.cpp: `PAD_NUM_FUNCTION_KEYS` for EditCodesForControls' function key loop; comments for EditString's letters
  and digits, the Mode switches' four control configurations, the sticks' dead zones and the mouse buttons.

## Decided

- Existing names only, no new includes. Same bytes.

`tools/bare-literals.py`: event.cpp 67 → 5, Pad.cpp 58 → 57.
