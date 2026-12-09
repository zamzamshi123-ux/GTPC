# Check a comment's "callers inline it" claim with a scan of the exe's direct calls to the copy

Family: tools

**Symptom:** a header comment says which callers call an inline's out-of-line copy and which inline it, and you're
about to rely on that, for example to judge whether moving the inline's body will change bytes or waits. Placeable.h's
note on `CPlaceable::SetOrientation(float, float, float)` (from #1674) said the large script handlers and
`CTaskUtilityLineUpPedWithCar::ProcessPed` call the copy at 439a80 and the other callers inline it.

**Try:** count the direct calls in the exe before trusting it. Read `.text` from `deps/compact/gta_sa_compact.exe` and,
at every `E8` byte, add the rel32 to the next instruction's address. List the calls whose target is the copy, and map
each call address to its function with `config/functions.csv`. aud55 (auditing #4106, no PR) found 24 calls to 439a80:
the cheats, CPickup::GiveUsAPickUpObject, six ProcessCommands handlers, ProcSurfaceInfo_c::AddObject, a Ped.cpp
function, CPedStuckChecker::TestPedStuck, CPlayerPed::SetupPlayerPed, CPopulation::AddPed, TaskCarAccessories.cpp's two,
a TaskCarUtils.cpp function, CTaskSimpleClimb, CTaskSimpleArrestPed, the Teleports of CAutomobile, CBike, CBoat and
CTrain, and CCarGenerator::DoInternalProcessing. Only `CRoadBlocks::GenerateRoadBlockPedsForCar` (461170) inlines it. So
the note had it the wrong way round. ordw folded aud55's corrected text into #4110 (Placeable.h:94-96), and the line
number in the note at Placeable.h:37 went from 28 to libGTASA's 27.

A scan finds only direct calls: a call through a pointer or a vtable won't show up. And a byte `E8` in the middle of
another instruction can make a false hit, so check that each hit's address falls inside a function, at an
instruction boundary. cl 13 decides inlining for each call site
([11-24-1445 (inline verdict)](2026-11-24-1445-cl-13s-inline-verdict-is-a-frequency-threshold-a-callee-of-early-e-stays-out-of-line-at-a-site-of-frequency-f-when-e-is-at-least-518-over-6-plus-1-over-f.md)),
so a function's size or how busy it is doesn't say which of its callers inline a callee.
