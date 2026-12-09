# 2026-12-04: (num4) Init_overlay's numbers named (#4452)

Init_overlay.cpp was first on num3's list of files with unexplained literals left: ped stats and the data loaders.

## Done

- `lights.h`: `NUM_EXTRA_DIRECTIONALS` (pExtraDirectionals' size), invented; used in lights.cpp and Init_overlay.cpp.
- `ValidateVersion`: peds.col's hidden version string, `VERSION_MAX_CHARS`, `VERSION_CHAR_SPACING`,
  `VERSION_CHAR_KEY` and `VERSION_PREFIX_LENGTH` (strlen("grandtheftauto3")), invented; `sizeof(version_name)` for
  its 64.
- Names already on main where it's the same quantity: `POPCYCLE_TIMESLOTS` and the `POPCYCLE_GROUP_*` type groups
  (popcycle.dat's columns), `ANIM_NUM_ASSOCGROUPS` (the 118 hard-coded anim groups), `MAX_PEDS_IN_PED_GROUP`,
  `MAX_CARS_IN_CAR_GROUP`, `MELEE_NUM_ATTACKS` and `MHIT_LEVEL_NUM`.

## Decided

- Left bare, each with a comment: the col models' sphere counts and subscripts (they walk the Set calls in order), the
  ped stats' default 50 (the middle of pedstats.dat's scale), the popcycle percentages, CCamera::Init's one-off timers
  and frame counts, the anim cache's 50, stream.ini's kilobytes, melee.dat's line numbers and anim frames (30 a
  second) and its hit sound numbers.
- AddAnimAssocDefinition's 7 is ModelIds.h's `MODEL_MALE01`, which Init_overlay.cpp doesn't include: the comment
  names it.
- Local `char` buffer sizes and the `strncmp` lengths of the keywords next to them stay as they are: the buffer or the
  string beside them says what they are.
- `#define`s and existing enums only, no new includes. Same bytes.

`tools/bare-literals.py`: Init_overlay.cpp 489 → 456 counted literals, lights.cpp 22 → 20 (the handling.cfg `case`s,
131 of what's left, were commented before).
