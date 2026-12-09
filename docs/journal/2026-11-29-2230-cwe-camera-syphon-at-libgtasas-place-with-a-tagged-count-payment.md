# 2026-11-29: #3751 (cwe) Camera's Process_SpecialFixedForSyphon at libGTASA's place, with a tagged count payment

**Asked (maintainer, after the user allowed tagged invented count payments):** land cpo8's WP-C, the Syphon move that
my first pass (2026-11-29-2130-cwe) found count-blocked, paying 51a740 and 51b850 with the backed symbols first and
tagged invented declarations for the rest, in the middle of the window.

## Done

- **The move:** CCam::Process_SpecialFixedForSyphon goes right after IsTimeToExitThisDWCineyCamMode, its place in
  libGTASA's lines (Camera.cpp:19261, after :18829). Ahead of GetVectorsReadyForRW, which it calls, it waited, and
  CCam(), CHandShaker() and CIdleCam()'s copies (517730-517760) came out ahead of it. At this place it's written in
  pass 1, and the three copies follow it, as in the original.
- **The window, re-measured on main 24baa5833** (probe.sh: k `extern int`s at Syphon's old place, try-func on the four
  fragile functions): k = 15..23 keeps 518500, 51a740, 51b120 and 51b850; 14 breaks 51b850, and 24 and above
  breaks 518500 and 51a740. On 885bdceef it was 16..26. #4394/#4395 moved it.
- **Backed symbols: none fit.** libGTASA's one PC-plausible local in the span, RotCamIfInFrontCar's `ForwardResult`
  (Android's text too), swaps the dot product's operands as a named local (2 bytes in 50a4f0), so it's out. The other
  DWARF locals are mobile: RenderQueue's `send`, `fBarHeight` from GetCutsceneBarHeight, the CHID two-player
  `is2ndPlayer`/`vec` and the touch ones.
- **The payment:** `enum eCamCountPayment` at Syphon's old place, which nothing reads: its tag and 18 enumerators are
  19 symbols, the window's middle. It's tagged `// FAKEMATCH (#4402): count payment`. il-dump: gHandShaker stays at
  117540, and "BUSTED", gHCM and persistantLampPostPosBirdy are 2 below main's (119162, 121167, 121512).

| | copies out of order (seq2) | LINK 7 image, bytes differ: compact / patched | `.text` in place |
|-|-|-|-|
| main 24baa5833 → this change | 170 → **167** (Camera.obj 11 → 8) | 23,030 / 21,607 → **22,422 / 20,999** | 0x426b29 → 0x426d81 |
| main 3a84264a8 (#4401) → this branch | 169 → **166** | 22,873 / 21,450 → **22,265 / 20,842** | 0x426bbd → 0x426e15 |

The bytes (build `matches`, relink `matches`), bssdump (identical), `.rdata` and `.data` stay the same, and own stays 0.
`count-windows.py --only Camera.cpp --shifts -2:2`: 518500, 51a740, 51b120 and 51b850 all match at -2..+2.

## Next

- #4402: find symbols PC had between gHandShaker and gHCM and put them in the enum's place.
- Camera's other 8 rows are 7 `.pch` rows and `~CVehicleCamTweak` (cpo8's census).
