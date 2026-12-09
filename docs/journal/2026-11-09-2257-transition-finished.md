# 2026-11-09: CEntryExit::TransitionFinished (#28)

**Done:** `CEntryExit::TransitionFinished` (`4404a0`, 1776 bytes) matches, from Android's source. PC changes these things:

- `FindValidTeleportPoint` is called on `ms_spawnPoint`, not `this`;
- there's no `bLoadingScene`;
- `g_interiorMan.Update()` is tested without `== true`;
- the extra colour's test is `extracol <= 0`.

`entryexits.h` gets the rest of Android's `EEFLAG_` defines. `entryexits.cpp` includes the headers the function needs (`garages.h`, `script.h`, `shopping.h`, `audiozones.h`, `clothes.h`, `ColStore.h`, `IplStore.h`, `TimeCycle.h`, `hud.h`, `rubbish.h`, `TaskSecondary.h`, `text.h`, `WaterLevel.h`). Its local `CRenderer` gets the inline `SetIsLoadingPriority`, since the real `Renderer.h` would clash with that stub.

**Learned:** the three symptom files. The wrong receiver is worth checking first whenever `this` sits in a stack slot.

**Next:** the rest of #28 (`GenerateAmbientPeds`, `EntryExitPool__atIndex` and the three unreferenced subs).
