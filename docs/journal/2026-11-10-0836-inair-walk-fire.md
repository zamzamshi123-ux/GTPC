# CEventInAir::AffectsPed and CEventPotentialWalkIntoFire::AffectsPed

## Done

- `CEventPotentialWalkIntoFire::AffectsPed` (`4b6890`, #36) matches. `IsAlive()` and the move state are separate ifs, the task test keeps its `||`, and the end is `return sphere.IntersectEdge(...) ? true : false;`.
- `CEventInAir::AffectsPed` (`4b0c00`) matches. The first test is Android's `||` of three task types, the damage/collision/attach tests are separate ifs, and the end is `if (!IsInAir) return false; if (!IsAlive()) return false; return true;`.

## Learned

- Both `x ? true : false` and `if (!x) return false; return true;` give `setne al`, but they put the shared `return false` block in different places, so try both. See the symptom note.
