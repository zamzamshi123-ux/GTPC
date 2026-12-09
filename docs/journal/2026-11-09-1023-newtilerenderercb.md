# 2026-11-09: NewTileRendererCB (#161)

**Done:** `NewTileRendererCB` (53d950) matches. It's Android's with PC's shadow block, the same as RenderScene's
(`zFix + (zFix * 0.25f - zFix) * lookDownAmount`, one RenderStaticShadows and one RenderStoredShadows with no
arguments), and its own two statics at 8cd4d4 (1/16777216) and 8cd4d8 (2.0), which sit before
GetLevelSplashScreen's `splashScreens` in data, so they're function-local statics here. Nothing in the binary refers to
the function.

**Learned:** the colours' alpha stores in all four arms are what gets the original's `ebx` (symptom file of the same
time), and `smallestZUnit * gBufferFixAmount` is what loads 2.0 first.

**Left:** #161's sub_53D680 and sub_53D830, which nothing refers to, and the four small subs that need an out-of-line
call in Main.cpp.
