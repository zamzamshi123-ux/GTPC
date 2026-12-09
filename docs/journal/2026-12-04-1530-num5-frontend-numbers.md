# 2026-12-04: (num5) FrontEnd's numbers (#4452)

Frontend.cpp had no #4452 note yet: its literals are the menus' layout on the 640 x 448 screen, font scales and CRGBA
components.

## Done

- dma.h's existing `DEFAULT_HUD_WIDTH` and `DEFAULT_HUD_HEIGHT` for the 24 `640.0f` and `448.0f` the file divides
  the screen by (StretchX/StretchY, the menu arrows, the bar chart, the help boxes' font scale, the map's limits).
- A comment after the includes for the rest: places and sizes on that screen, font scales, colours and fades, used
  once or twice and written as literals by Android's Frontend.cpp too; Frontend.h's MENU_* and SLIDER_* name the
  shared ones.

- hud_colour.cpp and MenuSystem.cpp: a comment each (the HUD colour table is data; the menu items' subscripts go with
  their parameters, and the colours are CRGBA components). Frontend_PC.cpp is left to the port's menu work.

## Decided

- Existing names only, no new includes. Same bytes.

`tools/bare-literals.py`: Frontend.cpp 418 → 394.
