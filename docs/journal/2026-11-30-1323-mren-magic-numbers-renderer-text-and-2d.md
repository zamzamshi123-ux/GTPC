# 2026-11-30: (mren-c) magic numbers: the renderer's text, 2D, signs, plates and culling (#4542, part of #4452)

## Done

- `font.h`: `NUM_FONT_TEXTURES` (2, CFont::Size and Sprite), fonts.dat's `FONT_NUM_PROP_CHARACTERS` and
  `FONT_REPLACEMENT_SPACE_CHAR` (208, also CFontSize::x's size less one), the glyph cell `FONT_GLYPH_SIZE` (32.0f) and
  `FONT_TALL_GLYPH_HEIGHT` (40.0f), `FONT_LINE_SPACING` (2.0f), GetTextRect's `FONT_TEXT_RECT_MARGIN` (4.0f),
  `FONT_BUFFER_SIZE` (512), GetStringWidth's `FONT_MAX_WIDTH_STRING` (400), `~h~`'s `FONT_HIGHLIGHT_SCALE` (1.5f) and
  SetScaleLang's `FONT_EUROPEAN_SCALE_X` (0.8f). The drop shadow's and edge's `* (RsGlobal.screenWidth / 640.0f)` are
  skeleton.h's `SCREEN_SCALE_X` / `SCREEN_SCALE_Y` (the same expression), and the width functions' `63` is `'?'`, as
  PrintChar already had it.
- `Draw.h`: `DEFAULT_FOV` (70.0f), the field of view CSprite::CalcScreenCoors' and the occlusion's screen scales are for.
- `Sprite.h`: `MAX_SPRITES_IN_BUFFER` (384) and CalcHorizonCoors' `SPRITE_HORIZON_DIST` (3000.0f).
- `sprite2d.h`: DrawBarChart's legend (`BAR_LEGEND_*`) and SetVerticesForSniper's `SNIPER_SCREEN_Z_BIAS` (1e-6f).
  IsVertexBufferFull's 1532 / 4090 are `TEMPBUFFER2DVERTSIZE - 4` / `TEMPBUFFERINDEXSIZE - 6` (room for one quad), and
  the bar's borders divide by skeleton.h's `DEFAULT_SCREEN_HEIGHT` / `DEFAULT_SCREEN_WIDTH` (#4576's).
- `credits.h`: the scroll's speed, centring width, end margin, the line and space heights, and RenderCredits' scales
  (`CREDIT_TEXT_SCALE` 1.1f, `CREDIT_SMALL_SCALE` 0.78f, `CREDIT_SECTION_SPACE` 1.5f; about 700 call sites).
- `CustomRoadsignMgr.h`: the palette ids, the draw, opaque and fade distances (squared), the fade's top alpha, the
  alpha test reference (`(void *)ROADSIGN_ALPHA_REF` with rwRENDERSTATEALPHATESTFUNCTIONREF), and roadsignfont's
  character and row sizes.
- `CustomCarPlateMgr.h`: the plate's 8 characters and platecharset's character size; Shutdown's loop is
  `CARPLATEMGR_PLATEDESIGN_NUM`.
- `occlusion.h`: CActiveOccluder's line and face counts, ProcessLineSegment's near clip, ProcessOneOccluder's depth
  range, extents' start and least screen sizes, NearCamera's distance, the far-away list's 16 a frame and
  IsEntityOccluded's radius scale and big-entity sizes.
- `zonecull.h`: Android's `ATTRZONE_*` flags (zonecull.h had three of its fifteen) for every accessor, Update and
  AddCullZone's tunnel split (`~0x880` is `~(ATTRZONE_TUNNEL | ATTRZONE_TUNNELTRANSITION)`), the three zone arrays and
  the mirror normal's hundredths.
- `worldscan.h`: ScanWorld's `MAX_WORLDSCAN_POINTS` (5) and its two search starts.
- `2DEffect.h`: the model files' name lengths (light textures, particle, ped queue script, entry-exit title, roadsign
  text), the older light format's direction (z 100) and the all-day entry-exit's shut time (24).
- `gridref.h`, `Lines.h`, `PlayerSkin.h`: the grid's size and squares, the line segments, and the skin editor's
  model offset, turn and light.

About 100 defines and some 1,500 named uses (700 of them the credits' scales). Names are invented and marked
`// real name unknown`, except zonecull's `ATTRZONE_*`, which are Android's (its own names, not the original's).

## Left

- Font: PrintChar's texture coordinates (`/ 16.0f`, `/ 12.8`, `0.0625f`, `0.078125f` and their small fudges),
  FindSubFontCharacter's and RemapCharacterWithoutGraphic's character codes, RenderString's `+ 52`, Shutdown's
  `c < 5` and the button sprite's 17.0f / 19.0f.
- Draw.cpp's 45.0f starting FOV and the aspect ratios; zonecull's `& 7` frame slots; occlusion's degree wrapping and
  box corners; the roadsign layouts' line and letter decoders (2dEffect.cpp) and getCharPXPY's cells; the car plate
  charset's `PY * 64`.

## For other owners

- Core/Camera.cpp:14841 `70.0f / CDraw::GetFOV()` is `DEFAULT_FOV` (Draw.h).
- ModelInfo/VehicleModelInfo.cpp:1832 `GeneratePlateText(plateText, 8)`: `CARPLATE_NUM_CHARS` (manim).
- Control/entryexits.cpp: `shutTime = 24` (294, 428) is `ENTRYEXIT_OPEN_ALL_DAY_SHUT_TIME`, and `strncpy(..., 8)` (330)
  `ENTRYEXIT_TITLE_LENGTH` (2DEffect.h); Core/FileLoader_overlay.cpp:2173's `shutTime = 24` too (mctl, mcore).
