# 2026-11-07: GetNearbyPeds as a nested accessor

**Done:** `PedIntelligence.h` gets a `CPedScanner` at 0x124 with `GetEntitiesInRange()`, in place of the bare
`m_nearbyPeds` array, and `CPedIntelligence::GetNearbyPeds()` returns `m_pedScanner.GetEntitiesInRange()`, as Android
has it. The build still matches and `try-func.py --all` has 0 failures.

**Learned:** why the original calls `GetNearbyPeds`' copy at 4893e0 from 672700 and 6669d0 while every other user
inlines it: with the nested accessor, a call inside a loop on a local's `this` isn't inlined (`go=0` at `early=-6`), and
`cl` calls it once before the loop (`docs/symptoms/2026-11-07-2258-*`). Both callers have Android's
`pPedAI->GetNearbyPeds()[i]` inside the loop. With this header and that form, #1035's `ScanForStuff` compiles to the
original's bytes and #1027's `ControlSubTask` loop matches, checked by compiling their branches with it.

**Decided:** only the ped scanner changes. `GetNearbyVehicles` stays direct, as its copy (5f1350) has no callers, so
nothing yet needs it nested. #963's full `CEntityScanner` layout has the same nested form, so either can land first.

**Next:** #1035 and #1027 can take Android's in-loop form once this lands. `ScanForStuff` also needs its
`CEventAcquaintancePedRespect` vtable labels renamed to pass the name check. `ControlSubTask` is still 4 bytes of frame
off, and the AddMessage calls after its loop differ.
