# CEventObjectCollision::AffectsPed and CEventLeaderEnteredCarAsDriver::AffectsPedGroup

## Done

- `CEventObjectCollision::AffectsPed` (`4ace30`, #36) matches. The original's first three tests (attached, no object, door) share a `return false` laid out right after them. Its end is `mov eax, 1` / `xor eax, eax`, which is a returned `&&`: `return !pPed->IsPlayer() && pPed->IsAlive();`. Combining `!m_pObject || bDoorPhysics` into one if put the shared block elsewhere (29 bytes).
- `CEventLeaderEnteredCarAsDriver::AffectsPedGroup` (`4b0ef0`) matches with Android's early returns, `if (pMember)` around the test, and a `membership` local taken before the loop. Calling `GetGroupMembership()` inside the loop put `xor esi, esi` before `lea edi, [eax + 8]`.

## Learned

- Both again came down to "no `||` among the early returns" (see the `2026-11-10-0620` symptom). A member pointer read once before a loop is a local in the source.

## Next

- Keep going through #36's unmatched functions: 4b08a0, 4b55e0, and the CloneEditable copies.
