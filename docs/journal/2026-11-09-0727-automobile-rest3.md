# 2026-11-09: Automobile.cpp's big leftovers, part one

**Done:** of the 13 bigger functions #1197 left on #273 and its two drafts, 9 were claimed, smallest first, and four
match: `ProcessEntityCollision`, `ProcessControlInputs`, `UpdateWheelMatrix` and `UpdateMovingCollision`.
`ProcessBuoyancy` went from 606 bytes off (and 0x38 too long) to 75 bytes of stack slots, the same size.

**Learned:**
- `ProcessControlInputs`'s mouse product, the one Bike.cpp's draft couldn't turn round, comes right with
  `CPad::GetAmountMouseMoved()` (the symptom file of 2026-11-08 is extended). The steering clamp is
  `CMaths::Max(-1.0f, CMaths::Min(1.0f, fSteer))`, the square with its sign is a .bss float as Bike.cpp's, and
  `nLastSteeringInput` was `CVehicle::m_nLastControlInput`.
- `UpdateMovingCollision` needed `CompressTranslationVector`'s body in sight: it's an inline in `CompressedFloat.h` now,
  as Android's, and `FileLoader.cpp`'s definition went (the out-of-line copy is still emitted there). Android's if/else
  around the work gave the original's late `push ebx`.
- `ProcessEntityCollision`: both MINs with the constant first, PC's own .bss float (`unk_c1c214`, zero) subtracted
  from the change, an if chain for the piece type, `BILLS_EXTENSION_LIMIT` in the first wheel test and the up vector
  first in a DotProduct.
- `UpdateWheelMatrix`: the solid axles' tilt in a local keeps the ASin arms' pushes apart.
- The try-func `--accept` of `UpdateMovingCollision` wrote `?Min@CMaths@@SAMMM@Z,max` again (12 bytes off in the full
  build); Automobile.csv's `_max` row is `_ZN6CMaths3MinEff` now.

**Decided:** `ProcessSwingingDoor` (4 bytes, x87 operand order), `PlaceOnRoadProperly` (50 bytes, HeightFound on the
x87 stack) and `MakeTyresMuddySectorList` (`this` not in edi) stay drafts with what else was tried in their comments.
The constructor wasn't started: its doors are cleared with one `rep stosd`, which wants Android's `CDoor()` constructor,
and that has broken `CTrain`'s and `CBoat`'s constructors before (#851, #902).

**Next:** the six still free (ProcessSuspension, HydraulicControl, VehicleDamage, ProcessAI, ProcessControl, PreRender);
try the `GetAmountMouseMoved()` getter on Bike.cpp's and QuadBike.cpp's `ProcessControlInputs` drafts.
