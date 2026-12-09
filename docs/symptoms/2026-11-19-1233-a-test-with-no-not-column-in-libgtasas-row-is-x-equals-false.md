# A test with no `!` column in libGTASA's row is `x == false`

Family: tools

**Symptom:** our `if (!x)` or `!p ? a : b` matches, but libGTASA's row for the condition has one column fewer than
r15c gives our text, and the positive form (`if (x) {...} else return`) puts the arms the other way round in cl 13,
which lays out an `if`'s arms in source order
([11-14-1140](2026-11-14-1140-both-exes-lay-out-the-then-arm-first.md)).

**Try:** `== false` (or `== NULL`) where the row has no column for the `!`; cl gives the same bytes:

- `CCamera::GetFadingDirection` (50adf0, #3416): row 11296 is the one column 6, which
  `if (m_bFading == false) return NOT_FADING;` fits;
- `CTaskComplexPartner::CreateFirstSubTask` (681f20, #3417): rows [8~ 62] fit
  `if (CAEPedSpeechAudioEntity::RequestPedConversation(pPed, m_pPartner) == false)`; Android's branch order is 16
  bytes off from +43 (ld2), and `!= true` 3 bytes;
- `CTheScripts::Save` (5d4c40, #3425): `StackPointer = pCurrActiveScript->PCStack[loop] == NULL ? 0 : ...` has one
  column, like row 2731.

`== true` adds no column either (`CPopulation::PlaceCouple`, 613d60, where the row's difference was the depth), so
check the depth before blaming the operator.
