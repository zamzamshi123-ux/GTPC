# 2026-11-07: CPhysical's second part (#6)

**Done:** on top of #975, seven more CPhysical functions match: `DettachEntityFromEntity`, `ApplyCollisionAlt`,
`ApplyFriction(float, CColPoint &)`, `ProcessShiftSectorList`, `PositionAttachedEntity`,
`ProcessCollisionSectorList_SimpleCar` and `ProcessShift`. Drafts: `ApplySoftCollision`
(both), `ApplySpringDampeningOld` (544100, which functions.csv splits at 544144), `ApplyFriction(CPhysical *, ...)`,
`ApplySpeed`, `ApplyCollision(CPhysical *, ...)`, `ProcessCollisionSectorList` and `ProcessCollision`. #975's three drafts
weren't touched.

**Learned:** PC's source differs from Android's in small, regular ways: arms in another order (bike before upside-down
in `ApplyCollisionAlt`, model 406 before 530), `*= -1.0f` for negation, an if/else chain where Android has a switch,
`vecHitNormal` zeroed and set by component, tweaks Android doesn't have (`unk_8cd7d0` in `ProcessShiftSectorList`), and
no `pList = NULL`. Function-local statics don't sit in `.data` in Android's order of declaration (`ApplySpeed`'s
`DOOR_LIMIT_BOUNCE_MULT` comes before `DOOR_LIMIT_ANGLE`), so two of `ApplyFriction(CPhysical *)`'s keep their labels.
The inlined `CTimer::SetTimeStep` in `ApplySpeed` and `ProcessCollision` is the open problem: the original selects the
value on the x87 stack, ours stores in each arm, and three spellings of the body gave the same code. Three symptoms:
headers that move another file's code, the `pList = NULL`, and static guards renumbered in the non-matching build.

**Decided:** Android's `operator*(CVector, CVector)` lives in `Physical.cpp`, as `Vector.h` can't take it without
breaking `PlayLoadedDialogue`, and the new `CColPoint` members go at the end of the class. `ScriptAudioEvents.h` is
Android's, copied whole.

**Next:** the drafts' comments say what differs. The CPhysical * collision pair and `ProcessCollisionSectorList` are the
biggest; `ApplySoftCollision(CPhysical *)` is down to a dot product's operand order and one `return false` block. The
small inline copies at #6's edges (404460-404590, 441130-441170, 45afb0-45b100, 470030-470150, 54e8b0-54e8d0) are
other files'.
