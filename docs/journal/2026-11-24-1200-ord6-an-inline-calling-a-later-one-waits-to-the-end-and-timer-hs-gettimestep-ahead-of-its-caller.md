# 2026-11-24: #3750 (ord6) an inline calling a later one waits to the end, and Timer.h's GetTimeStep ahead of its caller

**Asked:** find what holds the ~414 functions still out of place, diagnosis first. ord5 found that no amount of extra
IL frees Camera.cpp, Events.cpp, Vehicle.cpp, World.cpp, TaskAttack.cpp and the rest. Take two or three units
(Camera.cpp, Events.cpp, TaskPlayer.cpp's ProcessPlayerWeapon), find exactly what each held function waits for and what
releases it, write the rule down, and apply it where an allowed source change follows from it.

**Baseline:** 208c7f645, `matches`, `link7.py --compare` 416 of 11810 in 121 objects (414 in 119 with #4077). A scratch
`sweep.py` over the game's cl 13 units gives 403.

## Notes as I go

- *Probes.* The scratch `probe.py` puts a one-line function calling one inline at a chosen line of a unit and reports
  whether it comes out in place or in the end pass. In TaskPlayer.cpp, 314 lines in: `CPlaceable::GetPosition`,
  `CPlaceable::GetForward`, `CTimer::GetTimeElapsedInMilliseconds` and `CAnimBlendAssociation::GetTotalTime` wait.
  `GetTimeStep`, `GetTimeInMilliseconds`, `GetTimeElapsedInMillisecondsNonClipped` and `CAnimBlendHierarchy::GetTotalTime`
  don't. GetTimeElapsedInMilliseconds calls GetTimeStep, whose in-class body comes after it.
- *The rule, in scratch pairs* (kit/: `t2`-`t7`, with the build's flags and a `#pragma hdrstop`-made `.pch`): an inline
  calling an inline whose body comes later in the unit is compiled at the end of the unit, and its callers wait. This
  happens with or without the `.pch`. It doesn't change with 300 functions ahead, nor when an earlier function calls the
  later inline itself. In Events.cpp, 2,800 lines in, `v->Magnitude()` waits and `Magnitude2D()` doesn't. Written up in
  docs/symptoms/2026-11-24-1058-*.
- *Census.* The scratch `fwd.py` over our headers and over Android's finds 39 such calls in ours. Android's headers have
  all but six. CTimer's is #3751's form. The other five carry DWARF-cited comments: CWeapon's and CAnimNameDescriptor's
  constructors, CPlaceable::SetOrientation (GetPosition defined after the class), CAcquaintance and CPPTriPlantBuffer.
  fwd.py misses overloads. Our SetPosition(const CVector &) comes ahead of SetPosition(x, y, z), where Android has it
  the other way.
- *Which ones the original had.* Each was tested as a header change, swept, and then the changed units reordered.
  Before the reorder every change looked worse, because the definitions are ordered for the held state.
  - MagnitudeSqr ahead of Magnitude: TaskAttack.cpp 21 to 8. But Vehicle.cpp 15 to 18, Automobile.cpp 9 to 12,
    TaskGoTo.cpp 8 to 15 and carctrl.cpp 10 to 14, so the original waited, as the DWARF's order says. Reverted.
  - SetPosition in Android's order: 387 against 378 after the reorder. Reverted.
  - GetTimeStep ahead of GetTimeElapsedInMilliseconds: 378 against 403, with hud.cpp 3 to 0 and its function-local
    statics back in the original's order after its reorder. The original has three callers in place that nothing else
    holds: CIdleCam::ProcessIdleCamTicker (Camera.cpp), PlayerControlFighter (TaskPlayer.cpp) and
    CTaskSimpleChoking::ProcessPed (TaskAttack.cpp). Kept. #3751's call through GetTimeStep stays, so the bytes are the
    same.
- *TaskPlayer.cpp's ProcessPlayerWeapon* (the third function in the original) waits for Placeable.h's GetPosition and
  GetForward. Placeable.h isn't in the precompiled header's closure, so the unit parses it itself, and its inlines call
  matrix.h's precompiled accessors before they're ready (ord3's rule). ord5's pad at the top does free it, but the
  count goes 7 to 11 because the definitions were ordered for the wait. PedGroup.h first gives 10 and then 2 with
  reorder.py, and with Timer.h's change 0. Written up in docs/symptoms/2026-11-24-1059-*.
- *Include moves again*, filtered by the scratch `incpot.py` (each include to the front, scored by how many functions
  would be out of place with the held ones last) over the 116 units with anything out of place. The filter is loose:
  it doesn't model waits on the file's own functions. Each filtered candidate then went through reorder.py, the unit's
  `.bss` order against main's, and try-func. Kept: AEPedSpeechAudioEntity.cpp (Ped.h first, 5 to 2), World.cpp
  (copped.h first, 8 to 6) and TaskGoTo.cpp (Pad.h first, 9 to 8). Trailer.cpp's best move changes its `.bss` order,
  and Collision.cpp's and WaterLevel.cpp's give nothing after the reorder.
- *Camera.cpp.* CIdleCam::Reset's body is ready at its original place (11th): a copy of it there, as a free function,
  comes out in place. Moving the definition there and running `reorder.py --keep-sides` gives 29 (30 after Timer.h's
  change).
- *Events.cpp, left open.* In the original, ProcessDamage (4b3a20) sits between AffectsPedGroup and ComputeDeathAnim,
  and both of those are held in ours, by Magnitude and GetPosition. ProcessDamage calls nothing that could hold it: a
  function of the file compiled earlier and CPed::RemoveBodyPart. The same goes for ComputeResponseTaskType and the
  functions after it. Why the original has them among the held ones isn't found. GetDecisionMakerTypes is Android's
  header inline, which PC never inlines (it news a class), and as an inline in a scratch pair it holds nothing.

## Done

| unit | before | now | what |
|-|-|-|-|
| TaskPlayer.cpp | 7 | 0 | PedGroup.h first; Timer.h; definitions |
| hud.cpp | 3 | 0 | Timer.h; definitions |
| TaskAttack.cpp | 21 | 18 | Timer.h |
| AEPedSpeechAudioEntity.cpp | 5 | 2 | Ped.h first; definitions |
| World.cpp | 8 | 6 | copped.h first; definitions |
| onsctime.cpp | 2 | 0 | Timer.h |
| Camera.cpp | 31 | 29 | Timer.h; CIdleCam::Reset at its place; definitions |
| player.cpp, Planes.cpp, TaskJumpFall.cpp, Vehicle.cpp, TaskGoTo.cpp | | 1 fewer each | Timer.h; Pad.h first in TaskGoTo.cpp; definitions |
| TaskSecondary.cpp | 1 | 2 | Timer.h, the reorder's best |

Every changed unit's `.bss` has main's name order. `link7.py --compare` on 9a95fa925 with this: 387 of 11810 functions
out of place in 114 objects, against 414 in 119 after #4077 (sweep: 374 against 400 on 9a95fa925).

## Learned

- An inline whose body calls a later one is never ready before the end of the unit. Where our header's order or form
  differs from Android's or the DWARF's, test the other order. A copy of a ready inline comes out just ahead of its first
  out-of-line user, so a copy in an end-of-unit batch in the original (Magnitude's, at 4082c0 among streaming.cpp's) doesn't
  show that the inline itself waited.
- Judge any change to what waits only after reordering the units it changes. A raw sweep makes every such change look
  worse.

## Left

- Events.cpp's held run, above.
- Camera.cpp (29), TaskAttack.cpp (18), Ped.cpp (18), PedIntelligence.cpp (15), Vehicle.cpp (14): reorder.py's model
  predicts what it gets, and the model's floor and the count differ. That's waits on the file's own functions and the
  count-fragile sides, not header waits.
- Scratch: scratchpad/ord6/ (`probe.py`, `fwd.py`, `potential.py`, `incpot.py`, `applyinc.sh`, `rolane.sh`, kit/),
  backed up to ~/.cache/gtasa-maintainer/ord6/.
