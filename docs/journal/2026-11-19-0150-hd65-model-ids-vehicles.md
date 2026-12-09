# 2026-11-19: hd65, Vehicles' literal model IDs to ModelIds.h's names (#3350)

**Done:** the 12 files of src/Game/Vehicles that compare, assign, request or switch on a literal model ID use
`MODEL_*` from Core/ModelIds.h, which each of them includes (and only they): Automobile.cpp (204), Vehicle.cpp (176),
Planes.cpp (65), Heli.cpp (35), boat.cpp (22), Floater.cpp (18), cargen.cpp (13), train.cpp (6), Bike.cpp (5), and
MonsterTruck.cpp, WaterLevel.cpp and door.cpp (1 each). Same bytes: both exes match, try-func 0 failed.
- Replaced only where the number is certainly a model: compared with or assigned to `GetModelIndex()`,
  `m_nModelIndex` or a model-index variable (`nModelIndex`, `MI`, `GenPlane_ModelIndex`, cargen's `CarModelToUse` and
  `VisibleModel`), the argument of a streaming call or `CModelInfo::GetModelInfo`, or a `case` of a switch on one.
- Left as they were: ranges (`>= 374 && <= 381`, the IDs no IDE defines), comments quoting Android's text, and the
  `MI_*` globals.
- A trailing comment that only repeated the model's name (`case 407:  // firetruk`) went with the literal.

**How:** a script in the scratchpad, not committed: a regex for each of the forms above, the switch's braces
tracked for its cases, every hit printed and read before applying.
