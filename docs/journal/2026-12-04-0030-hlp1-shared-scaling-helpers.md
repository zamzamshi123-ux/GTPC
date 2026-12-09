# 2026-12-03: screen and HUD scaling through the shared helpers (#4892, hlp1)

The second of the shared-helper PRs adds the scaling section to Core/dma.h, the same as Android's
(Almamu/gtasa-android-matching#2909). DEFAULT_SCREEN_WIDTH/HEIGHT now means what the report says: 640 x 480,
RsInitialize's window, which was skeleton.cpp's RS_DEFAULT_SCREEN_WIDTH/HEIGHT. The HUD's 640 x 448, which those
names used to mean, is DEFAULT_HUD_WIDTH/HEIGHT at every use. skeleton.h's SCREEN_SCALE_X/Y is now
SCALE_HUD_X/Y, with the same expansion (349 sites). 115 bare `RsGlobal.screenWidth / 640` ratios are
HUD_MULT_X/Y, 25 `screenWidth - SCALE_HUD_X(x)` are HUD_RIGHT_X, 32 are HUD_BOTTOM_Y and 10 `screenHeight / 2 -
SCALE_HUD_Y(y)` are HUD_CENTER_Y. DEFAULT_VIEWWINDOW and DEFAULT_ASPECTRATIO are CameraSize's 0.7 and 4/3 in
Init_overlay.cpp and Main.cpp, and CDraw's default aspect ratio (Draw.cpp).

**Brackets matter here** (docs/decompiling.md#the-scheduler). SCREEN_WIDTH is `((float)RsGlobal.screenWidth)`, and
putting it at the 8 sites that write the cast out moved CCamera::CalculateFrustumPlanes (734 bytes),
CPostEffects::ImmediateModeFilterStuffInitialize and the stencil shadows' RenderStencilShadows. Those sites keep
their written-out cast, and HUD_MULT_X/Y spell their ratio out rather than going through SCREEN_WIDTH. The
`screenWidth * (1.0f / 640.0f)` forms (82 lines) are another shape with other bytes, so they stay written out too.
The `size * HUD_MULT_X` sites aren't turned into SCALE_HUD_X(size) either: the macro's brackets are more nodes, and
several of these sites are written without them on purpose (darkel.cpp's comment).
