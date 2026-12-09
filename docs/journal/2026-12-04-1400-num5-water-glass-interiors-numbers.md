# 2026-12-04: (num5) WaterLevel.cpp's, glass.cpp's and InteriorGroup.cpp's numbers (#4452)

## Done

- `WaterLevel.h`, invented: `WATER_MAX_POLY_SIZE` (168: with bSplitBigPolys a flat polygon wider or longer is drawn
  as two halves). Existing: Boat.h's `MAX_WAKE_GENERATING_BOATS` for the wakes' loop.
- glass.cpp: the highlight and shattered buffers' flush tests are glass.h's `GLASS_SHATTERED_FIRST_INDEX - 7`,
  `GLASS_SHATTERED_FIRST_VERTEX - 4`, `GLASS_REFLECTION_FIRST_INDEX - 7` and `GLASS_REFLECTION_FIRST_VERTEX - 4`
  (the next part's start, less one pane's two-sided triangle and a spare), where they were 2041, 1020, 3065 and 1532.
- InteriorGroup.cpp: the existing `MAX_GROUP_INTERIORS` for the twelve loops over m_pInteriors and nodeOffsets'
  size; `CDecisionMakerTypes::DECISION_MAKER_PED_INDOORS` for the three SetPedDecisionMakerType(7) calls.

## Decided

- Comments next to num1's tuning ones: WaterLevel.cpp's buffer quads, greys, periods, debug colours and wake slices;
  glass.cpp's triangle subscripts, collision corners and random spins; InteriorGroup.cpp's exit point subscripts,
  office hours, one-off counts and Android's list sizes; CoorsWithTriangle's layout and the bounding box's corners.
- `#define`s and existing names only, no new includes. Same bytes.

`tools/bare-literals.py`: InteriorGroup.cpp 98 → 82, WaterLevel.cpp 358 → 354, glass.cpp 134 → 134 (its four
buffer limits became names less small offsets; the rest is explained in comments the scan doesn't see).
