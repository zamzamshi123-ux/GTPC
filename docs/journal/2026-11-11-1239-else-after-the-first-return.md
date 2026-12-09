# 2026-11-11: four drafts matched with an `else` after the first return

**Done:** went back over old game drafts (score 0.85+, untouched since 2026-11-09). Four now match:
`CPedGroupIntelligence::AddEvent` (5f7470), `CPedGroupPlacer::PlaceChatGroup` (5fce80) and `PlaceRandomGroup` (5fd330)
in PedGroup.cpp, and `CTaskComplexFollowPointRoute::CreateNextSubTask` (671630) in TaskGoTo.cpp. Each one only differed
in which copy of a shared early return cl kept. Putting the rest of the function in an `else` after the first return
fixed all four (docs/symptoms/2026-11-11-1230-an-else-after-*).

**Learned:**
- Sweeps of every eligible draft, run as scripts: (1) each 0.85+ draft compiled with its own `#ifdef` taken away matched
  none of 324; (2) the `else` form tried at the first top-level early return of 133 drafts matched these four.
- For drafts that only differ by an integer instruction scheduled around an `fld`/`fmul`, pads at the top of the file
  and pads just ahead of the function, `/G3`-`/G7` and the form of the constant changed nothing
  (docs/symptoms/2026-11-11-1230-an-integer-*).
- Also tried and left as they were: IsApproachable, StealthKill::ProcessPed, ChooseAttackPlayer, both
  FindNodeCoorsForScript, PedScriptedTaskRecord::Process, QuadBike::ProcessControl, DrawWindow, GetCameraAvoidVehicle,
  AddPedAtAttractor and LoadCarGenerator. None of these got closer.

**Decided:** no FAKEMATCH. An `else` after a `return` is an ordinary way to write code, and it doesn't change what the
function does.

**Next:** the else sweep only tried the first early return of each function. Trying the later ones is slower (about a
minute per function) and still untested.
