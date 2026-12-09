# 2026-11-30: (mped) magic numbers: ped intelligence and groups (#4512, part of #4452)

## Done

- `Peds/PedIntelligence.h`: `NUM_INTERESTING_EVENTS` (8) for CInterestingEvents' m_Events and its six loops;
  CDecisionSimple's arrays and loop use the existing `CDecision::MAX_NUM_CHOICES` (6).
- `Peds/PedIntelligence.cpp`: CAttractorScanner's loops are `MAX_NUM_QUEUE_TYPES` and its 4 and 7 are `QT_SHELTER` and
  `QT_SCRIPTED` (2DEffect.h's ePedQueueType, Android's); the three sector clamps' 119s are `NUM_SECTORS_X/Y - 1`.
- `Peds/PedGroup.h`: `PEDGROUP_PLACER_MAX_HIT_ENTITIES` (9), for the placer's two hit lists. PedGroup.cpp's
  `case 5` is `DEFAULT_TASK_ALLOCATOR_RANDOM`, and SetTask's loop is `CPedGroupMembership::MAX_NUM_MEMBERS`.

About 30 literals.

## Decided

- CAttractorScanner's arrays in PedIntelligence.h keep their `10`: the header doesn't read 2DEffect.h (C2dEffect is
  only declared), and an include for three arrays isn't worth it. The same goes for CDecision::Set's `[4]` and `[6]`
  (EventSources.h, TaskSecondary.h) and CDecisionMakerTypes' `[96]` (EventTypes.h).
- PedAttractor.h's GetType returns stay numbers for the same reason; its file's other numbers are already named statics.
- PedGroupPlacer's `42.5f`s want the population's `POP_PED_CREATION_MIN_DIST` (#4528); they wait for it.
