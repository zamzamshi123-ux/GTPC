# 2026-11-24: #3750 (ord7) the original is Android's order in passes, and reorder.py tries it

**Asked:** the questions ord6 left (journal 2026-11-24-1200-ord6-*). Find why the original holds Events.cpp's
ProcessDamage, ComputeResponseTaskType and the functions after them, though they call nothing that waits. Then what the
held functions of Camera.cpp, TaskAttack.cpp, Ped.cpp, PedIntelligence.cpp and Vehicle.cpp wait for, and the rest of
ord6's census of inlines calling later inlines.

**Baseline:** #4082's tree (1165a769d, then 34980f7a1 with #4083), `matches`, `link7.py --compare` 387 of 11810 in 114
objects; a scratch `sweep.py` over the game's cl 13 units gives 374.

## Notes as I go

- *Events.cpp is Android's order.* Android's definitions listed with each one's PC address (scratch `andord.py`) are
  the first pass and then three held passes, each in Android's order. ProcessDamage (Android's line 1499) calls
  ComputeBodyPartToRemove (1507), defined below it, and the InformFriends/InformGroup functions near the top call the
  Flush defined after them. Ours had been put in an order fitted to its own holds. Written up in
  docs/symptoms/2026-11-24-1400-*.
- *ComputeResponseTaskType's pass* is GetDecisionMakerTypes': Android's in-class body news the class, whose constructor
  comes later in the class, so it's compiled at the end (ord6's rule) and its callers wait. As Android has it (script.cpp's
  definition gone, the COMDAT LINK keeps is script.obj's, the original's 4684f0): sweep 374 to 365 before any reorder,
  Events.cpp 3 in Android's order, the same bytes, and PedIntelligence.cpp's `.bss` the original's with two zero
  initialisers. It flips count-fragile 51a740 and 5f8180 in the link, and their windows need 6-12 and 3-8 fewer symbols,
  so it's out of this PR.
- *Android's order everywhere.* Compiled as it is (scratch `andsort.py`), it beats ours in 33 units (Ped.cpp 18 to 7,
  PedIntelligence.cpp 12 to 4, Vehicle.cpp 14 to 7). So reorder.py has Android's order as a candidate (twice: with
  and without its declarations rule), and a fix: two overloads of a prototype-less free function (Vehicle.cpp's
  SetVehicleAtomicVisibilityCB) each counted as the other's user, so neither was ever ready and both went to the end.
- *Camera.cpp* (29): every candidate fails try-func, Android's order included. Not followed further.
- *Census:* ord6's `fwd.py` over our headers finds the same 39 calls. The kind it misses is a `new` of a class whose
  constructor comes later (GetDecisionMakerTypes); the other header `new`s are virtual `Clone`s, emitted with their
  vtables. A scratch `hinl.py` lists 386 functions our `.cpp` files define that Android has as header inlines. That's a
  lead, not checked one by one.

## Done

`reorder.py --rounds 2 --time 90` with the Android candidate, over every unit with anything out of place, twice (the
second after the overload fix). Then Events.cpp, PedIntelligence.cpp and the units #4083 changed again on main. No guard
renames.

| unit | before | now |
|-|-|-|
| Ped.cpp | 18 | 3 |
| PedIntelligence.cpp | 15 | 7 |
| Vehicle.cpp | 14 | 6 |
| Events.cpp | 15 | 8 |
| specialfx.cpp | 8 | 0 |
| garages.cpp, Renderer.cpp, TaskAttack.cpp | 5, 4, 18 | 1, 0, 14 |
| pathfind.cpp, record.cpp, Object.cpp, WaterLevel.cpp | 6, 3, 8, 5 | 3, 0, 5, 2 |
| 18 more | 1-2 each | 1 fewer or 0 |

Every changed unit's `.bss` has main's name order, but specialfx.cpp's, whose function-local statics now come out in the
original's order (MatLTM at c803e8, then DirectL and AmbientL). `link7.py --compare`: 295 of 11810 out of place in 98
objects, against 387 in 114.

## Learned

- The original's sources were defined in Android's order. A held function is held for the same reason in both, so
  Android's order is the first thing to try, and what it leaves points at a header or a form.
- Forms that look like an inline moved out of its header (GetDecisionMakerTypes) can be what decides a pass.

## Left

- GetDecisionMakerTypes in the class: Events.cpp 8 to 3, PedIntelligence.cpp and Init_overlay.cpp better too, but
  51a740 and 5f8180 need 6 or more fewer symbols. That needs the maintainer's decision.
- Events.cpp's CanTreatBuildingAsObject and WalkIntoObject::AffectsPed (both of GetColModel(int)'s callers, held in the
  original) and WalkIntoFire::AffectsPed.
- Camera.cpp 29 (candidates fail try-func), TaskAttack.cpp 14, Matrix.cpp 12, carctrl.cpp 10, Automobile.cpp 9.
- Scratch: scratchpad/ord7/ (`andord.py`, `andsort.py`, `andbatch.sh`, `rocand.py`, `hinl.py`, `gates.sh`), backed
  up to ~/.cache/gtasa-maintainer/ord7/.
