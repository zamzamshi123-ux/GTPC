# 2026-12-04: (num4) the ped intelligence's numbers named (#4452)

PedIntelligence.cpp's literals are table sizes, decision maker slots, the decision file's columns and the event
tables.

## Done

- `PedIntelligence.h`: `NUM_INTERESTING_ENTITIES` (m_pInterestingEntities, newest first), invented, for the list's
  loops, the shift down and the last entry, and LookAtInterestingEntities' candidates.
- Existing names: `MAX_NUM_ACQUAINTANCE_TYPES` (the acquaintance events' list, the original's bug of four entries
  filled and five passed kept) and `DECISION_MAKER_MISSION5` for the 15 where the mission decision makers' last five
  slots begin (Android writes 15); `sizeof(line)` for the decision file's reads.

## Decided

- Comments in place of names: the event categories' priorities and durations (tables of tuning, as Android writes
  them), the decision line's choices (the sscanf arguments' subscripts, 0 to MAX_NUM_CHOICES - 1) and the scan's 16
  peds.
- `#define`s and existing enums only, no new includes. Same bytes.

`tools/bare-literals.py`: PedIntelligence.cpp 190 → 178 counted literals.
