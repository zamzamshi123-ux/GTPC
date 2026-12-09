# FAKEMATCH cleanups, game code list B (fmB)

About 65 open `cleanup` issues in game code (the fmB list, units of open PRs and Camera.cpp left out). Each got the
plain form (usually Android's) on current main first, then a short search where a lever from the brief applied.

- Closed (10): #1276, #1129, #1103 (no-op float casts: brackets or DEGTORAD, symptom 2026-11-12-1331), #933 (Android's
  X, Y, Z order), #537 and #647 (Android's text, after header changes), #916 (DrawRadarMask without `align(8)`), #869
  (Android's middle with the product bracketed), #724 (IsBeatInfoPresent as a `bool` returning
  `beatInfo && beatInfo->bBeatInfoPresent`: `&&` gives the full-eax `mov eax, 1` / `xor eax, eax` that an if/return
  bool doesn't, and the WinMain caller tests `al`), #557 (the mike constants static again, by compiling the
  GetPositionRelativeToCamera draft outside NONMATCHING; its alias rows became `__local_` rows).
- Not closed, natural forms still off: #1011, #1051, #994, #983 (Android's case order plus each `pNextSubTask = X` as a
  `return`, 31 forms, all worse), #972, #887, #831 and #1270 (parentheses searches and natural locals), #908, #744,
  #712, #677 (only both-arm stores match), #629, #636 (16 pointer/array/ternary mixes), #583, #1736, #491, #873, #798,
  #769, #738, #719, #859, #1111 (32 MAX/sign/bracket forms), #1751/#1029 (each redundant store removed singly), #788,
  #1525, #614.
- #664: `int32 index; ... index = 0;` placed just before the `pList` load (after the `gpAnimBlendClump` store) matches,
  as does `int32 index = 0;` there; Android's `= 0` among the top declarations doesn't. Still a statement-order lever.
