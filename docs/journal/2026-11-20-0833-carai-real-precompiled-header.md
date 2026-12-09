# 2026-11-20: carai, the real precompiled header, with UpdateCarAI in Android's text (#2746, #2674, #3382)

**Done:** build.py precompiles realpch's list (`src/Game/precompiled.h`) instead of an empty header, and the build
matches under it.
- **UpdateCarAI (41da30)** is Android's text, without #2674's five KeepIt probes. In carai.cpp, player.h is included
  right after carai.h.
- **RequestTxd** (#3258's placeholder) is defined in streaming.cpp, so cl doesn't inline it in RequestModel (4087e0).
- **ColStore.h** has Android's three bodies back in the class (#3382's part for it). ColStore.cpp's `.bss` keeps the
  original's order.
- **The header's payment is 6**, from libGTASA's DWARF-only declarations, all ahead of weather.h:
  - CClock::SetMillisecondsPerGameMinute and GetMillisecondsPerGameMinute;
  - CDraw::InitialiseFog;
  - CTxdStore::GetSize;
  - CPointLights::RenderSmogEffect.
- **Two units have payments of their own:**
  - Camera.cpp: CWaterLevel::CreateSeaLifeForms (DWARF-only, Android's text, 4 symbols).
  - PedGroup.cpp: TaskGoTo.h goes ahead of TaskBasic.h. This puts CTaskComplexSequence's constructor at 1 of its 0-5.

**Learned** (docs/symptoms/2026-11-20-0833-*):
- **UpdateCarAI's slots follow FindPlayerCoors's symbol number.** The number isn't the function's temporaries. A Sqrt
  distance's x-term commute rank adds the called function's symbol number in its low 16 bits. So whether the two
  GetPosition() pointers swap depends on how many symbols the unit has ahead of player.h's FindPlayerCoors.
- **The KeepIt text and Android's text have separate bands.**
  - The KeepIt text needed 0-416 more symbols there than the empty header gave.
  - Android's text needs 967-3862 more (not 1594-1660).
  - The real header gave 4078 more, so neither text matched.
  - With player.h moved, the count is 2254.
- **carai.cpp's Android include list is sorted by path**, so its order isn't evidence.
- **Under the real header, a payment's place inside the precompiled list matters.** Loadingscreen.h's IsPaused, after
  weather.h, broke AEPoliceScanner's 4e6f60, where the same 6 at the top didn't.
- **Shifts at the header's top** (0-63, before the payments), where each fragile function differs:
  - PedGroup's 5f8180 everywhere but 30-35;
  - Stats' 55a780 at 0, 7, 10, 12, 15, 16, 20, 22-26 and 29-34;
  - ControllerConfig's 52fe10 at 2-5, 8-11 and 15-17;
  - carctrl's three at 19, 20, 26, 27 and 31-36;
  - StencilShadows' 710d50 at 22-35;
  - AEPoliceScanner's 4e6f60 at 7 and 22-29, and ten of its functions from 38 on;
  - Init_overlay's 5bd830 at 0-3 and 53-58;
  - Camera's four together only at 9-11 (51a740 at 0-8, 12-15 and 29-44, 51b850 at 16-44, 518500 at 25-31, 51b120
    at 0, 1 and from 45).

  At 6, only 5f8180 (its unit at +24..+29) and 51a740 (its unit at +3..+5) were left.

**Next:**
- #3382's other files: streaming.cpp's and AnimManager.cpp's definitions in the reverse of the original's order, then
  `data-rows.py bss`.
- #2674 closes with this.
