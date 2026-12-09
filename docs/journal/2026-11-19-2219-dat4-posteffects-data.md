# 2026-11-19: dat4, PostEffects.cpp's and PointLights.cpp's `.data` from source, paid in PostEffects.h (#2746)

**Done:**
- **PointLights.cpp** defines `FogSizes` with Android's values. It's a non-const global (`?FogSizes@@3PAMA`), where
  Android has a static const, and it is the file's `.data` (8d5068-8d5088).
- **PostEffects.cpp** defines the 65 globals with values that its `.data` holds (8d5088-8d5208), with Android's values
  (PostEffects.cpp:75-183 there), in the original's order. That order is Android's, except for these:
  - `m_waterCol` comes after `m_waterFreq`;
  - `pe_index` and an unread copy of it (8d5180) come before `m_bColorEnable`;
  - `FX_SPEED_VARS` and `TEST_SPEEDFX_OLD_VALUES` come next;
  - `m_DarknessFilterAlpha` is last, as 170, where Android works it out from `m_DarknessFilterAlphaDefault` at startup.

  The copy has no name in the asm, which labels it as part of `unk_8d5174`. It's `pe_indexCopy` now, with a "real
  name unknown" note. It's external because cl drops an unread static. `m_CCTVcol` is an RwRGBA, as the other
  colours already were: a CRGBA's out-of-line constructor gave the file one more `.CRT$XCU` entry than the original
  has. `data-rows.py data` placed both files' sections, and `asm/data/008d5068_unk_8d5068.asm` is gone. 8d5208-8d5218
  (1, 130.0f, 0.8f, 1, read by nothing) stays asm as `008d5208.asm`; whose it is isn't known.
- **The count.** PostEffects.h needed Android's `m_bSeamRemover`, `m_SeamRemoverMode`,
  `m_SeamRemoverShiftBottomRight`, `m_hilightStrength`/`Scale`/`Offset` and `m_smokeyStrength`/`Distance` (8 symbols).
  Camera.cpp and Init_overlay.cpp read the header, and with those 8 alone `Process_DW_BirdyCam` (51b850) and
  `LoadHandlingData` (5bd830) differ. A count-windows.py top-of-file map doesn't predict a header edit here:
  ProcessArrestCamOne (518500) follows symbols on both sides, and its +9 window from the map failed in the real header.
  So the sweep was done with the real header, appending Android declarations ours lacked one at a time and running
  try-func.py on both units for each count. On 249c1a9f1, as extras on top of the 8:
  - 0 to 16 extras: at least one of the five differs at every count;
  - 17 or 18 extras: all five match;
  - 19 to 21 extras: 51a740 differs;
  - 22 extras: all five match;
  - 23 or more extras: 51b850 differs.

  pay's #3507 (2d82086de) changed headers that Camera.cpp reads. On that commit only 17 and 21 extras keep all five.
  Each of the first ten extras is a function whose cost runs from 2 to 6 symbols. The header has 17: ten Android
  function declarations (HighlightGlow, MotionBlur, OutofFocus, SetGrayScaleCLUTRaster256, GetRasterInfo,
  DepthOfFieldWithZFog, HeatHaze, FlashBang, SmokeyFilter, GetZBufferRasterInfo), the other three seam remover
  members, `m_bHilightEnable`, `m_hilightMblur`, `m_smokeyEnable` and `m_defScreenXPosn`. The windows are one
  declaration wide, so the next header change that Camera.cpp or Init_overlay.cpp reads will likely have to re-pay
  here. To re-pay, write the header with N of these extras for each N, run `try-func.py src/Game/Core/Camera.cpp` and
  `try-func.py src/Game/Core/Init_overlay.cpp` on each version, and keep an N at which all five match.

**Learned:** for a header that a count-fragile unit reads in the middle of its key symbols, sweep with the header
itself, not a `/FI` pad: 518500's windows differ between the two.
