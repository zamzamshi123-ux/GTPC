# 2026-12-04: (num4) specialfx's numbers named (#4452)

specialfx.cpp's literals are checkpoint types, buffer sizes and the immediate-mode geometry of the streaks, traces,
lights, texts, screens and mirror.

## Done

- `specialfx.h`: `MARKER3D_MAP_NOT_READ` (m_LastMapReadX before the first ground read), invented.
- specialfx.cpp, invented: `STREAK_NUM_VERTICES` and `STREAK_NUM_INDICES` (the motion blur streak's quad) and the
  mirror's render targets, `MIRROR_BUFFER_WIDTH`/`_HEIGHT` and `MIRROR_BUFFER_LOW_WIDTH`/`_HEIGHT`.
- Existing names: `CHECKPOINT_TORUS_UPDOWN` and `CHECKPOINT_TORUS_DOWN` for the checkpoint types 7 and 8, and
  `MAX_NUM_USER_3DMARKERS` for User3dMarkerDelete's bound.

## Decided

- Comments in place of names: the streak's index list and fade, the bullet trace's crossed quads, the bright lights'
  fans and buffer headroom, the shiny texts', screens' and mirror's quads (their corners are the subscripts), the
  markers' and checkpoints' defaults, the video camera and snapshot overlays, and the screens' 32-second camera cycle.
- `#define`s and existing enums only, no new includes. Same bytes.

`tools/bare-literals.py`: specialfx.cpp 421 → 400 counted literals.
