# CEventPotentialWalkIntoPed and CEventGunShot's AffectsPed

## Done

- `CEventPotentialWalkIntoPed::AffectsPed` (`4ae800`, #36) matches with `!m_pOtherPed` and the move-state test as separate ifs, and Android's final `if (pTask == NULL || !CTask::IsGoToTask(pTask)) return false; return true;` kept. (`if (pTask && IsGoToTask) return true; return false;` matches too.)
- `CEventGunShot::AffectsPed` (`4b2cd0`) matches with the firing-entity null test and the same-group test as separate ifs, and `pPed == m_pFiringEntity || pPed->IsPlayer()` joined. Joining `!IsAlive()` with either of those works as well.

## Learned

- Both drafts had the same note: the first tests get an epilogue of their own and the later ones share the one at the end. That comes from separate ifs at the top and an `||` further down. Splitting the `||`s alone gives the early tests their own epilogues; joining every test leaves only the one at the end. See [one || anywhere puts the shared false block last](../decompiling.md#conditions-switches-and-branch-layout-flow).
