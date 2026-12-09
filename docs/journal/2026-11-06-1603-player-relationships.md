# 2026-11-06: CPlayerRelationshipRecorder

**Done:** 6 of the 9 functions of `Game/Task/PlayerRelationships.cpp` (#251), with Android's source as it was, including the
function-local `static` in `GetPlayerRelationshipRecorder`.

**Learned:** Android's source for `AddRelationship` is odd, with a loop that returns on its first pass, but it's what the
original compiles to: it only looks at record 0.

**Decided:** `RecordRelationshipWithPlayer` stays in asm until the task system and `CPed` have headers. `sub_61A320` and
`sub_61A330` have no references and don't look like this class, so they stay too, and #251 stays open.

**Next:** more chunks.
