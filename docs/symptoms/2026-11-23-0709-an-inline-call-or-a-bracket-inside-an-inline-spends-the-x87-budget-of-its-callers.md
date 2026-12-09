# An inline call or a bracket inside an inline spends the x87 budget of its callers

Family: floats

**Symptom:** you change an inline's body to a form with the same code (a member read for an accessor call, more or
fewer brackets), and in a large caller a later square swaps which operand it keeps
([2026-11-11-1723](2026-11-11-1723-a-squares-kept-operand-is-a-function-wide-budget-spent-in-source-order.md)), with
no other byte changed. `CTimer::GetTimeElapsedInMilliseconds` as `(ms_fTimeStep / 50.0f) * 1000.0f` changes only
CTaskSimpleGunControl::ProcessPed (625270): its later MagnitudeSqr at 6258df squares z, x, y with other stack slots. The
same body with two pairs of brackets, `((ms_fTimeStep / 50.0f)) * 1000.0f`, keeps it. So does
`(GetTimeStep() / 50.0f) * 1000.0f`, and so does the old `GetTimeStepInSeconds() * 1000.0f`. Without any brackets,
`ms_fTimeStep / 50.0f * 1000.0f` folds the constants another way (gangwars.cpp's `-1000.0f`, 11 of TaskAttack.cpp's
functions). In CPlayerPed::ProcessControl (60ea90), `GetAnimLoopEnd(false)` and `GetAnimLoopStart(false)` for the minigun's
`m_animLoopEnd`/`m_animLoopStart` make the later 2D speed magnitude pop y. Any one of the condition's other accessor
calls written as its member read gives the budget back (`pAnim->m_fCurrentTime` for `GetCurrentTime()`, or
`m_fTimeStep` for `GetTimeStep()`). That was try-func compiling private members as accessible: with both members
public, `pAnim->m_fCurrentTime` keeps the 10 bytes and `pAnim->m_fTimeStep` is 13 from +199 (cpy2, 2026-11-23).

**Try:** count an inline's nested calls and its brackets as part of what it costs its callers. Choose between same-code
bodies by the large callers that read them (try-func the units that use the inline, not just its own copy). Then
check the forms against the copies in the original: an inline whose body calls another inline makes every user write out
that one too, so a missing copy rules the nested call out (carai.cpp's GetTimeElapsedInMilliseconds at 41bd30 has no
GetTimeStepInSeconds next to it, and GetTimeStep's is there at 41bd50). try-func compiles private members as accessible,
so check a member-read form with build.py before taking it.
