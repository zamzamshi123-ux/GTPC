# 2026-11-14: solo66, the link-direction macro moves to pathfind.h

**Done**
- Looked for the `DirXb * 0.01f` product in src/ outside carctrl.cpp: only Route.cpp's `CAutoPilot::ModifySpeed`
  (41b980, 8 sites) and trafficlights.cpp's `CTrafficLights::ShouldCarStopForLight` (49d610, 6 sites).
- line-diff before: ModifySpeed's four direction lines were ours `[16 26 32 41(43)]` against libGTASA's `[12 41(43)]`,
  the same structural hunk solo64 saw in carctrl.cpp. ShouldCarStopForLight's `Offset = ... * (pLink->DirXb * 0.01f) +
  ...` statements were 13 columns of ours against 9 of the original's (5 on its first line, 4 on its second), the
  bracket at one column right after the outer `*`.
- Moved `UNK_MACRO_422760` from carctrl.cpp to pathfind.h, above `CCarPathLink`, and wrote all 14 sites through it.
  line-diff after (with the macro passed as `--prelude`, as Android's file lacks it): ModifySpeed's hunks are all
  same-count (`[15 49 51]` against `[12 41 43]`), and ShouldCarStopForLight's are 9 columns against 9.
- Build matches with no pad flipped (a macro adds no symbol), and both functions still match.
- GenerateOneRandomCar (430050) left alone: zsrv's steam2 claimed it at 12:12 and the claim hadn't lapsed.

**Learned**
- The name's length holds in all three files. From the macro's column to the next operator is 29 characters in
  ModifySpeed (`MACRO(pOldLink->DirXb) *`, with the 15-character member) and 26 in ShouldCarStopForLight
  (`MACRO(pLink->DirXb) +`, with a 12-character one). Both come to an 11-character name with the member as the argument.
- Nothing in Android's headers or libGTASA's DWARF names it: `CCarPathLink` has no direction method (only
  GetCoors/GetCoorsX/GetCoorsY/SetCoorsX/SetCoorsY/OneWayLaneOffset), and ModifySpeed's inlines are only
  GetTimeInMilliseconds, IsRegionLoaded and FindLinkPointer. The placeholder stays.

**Next**
- GenerateOneRandomCar's eight sites once steam2 releases it.
