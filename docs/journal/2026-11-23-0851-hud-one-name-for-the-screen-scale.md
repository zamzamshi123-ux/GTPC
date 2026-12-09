# 2026-11-23: hud, one name for the screen scale (#3906)

**Asked** (maintainer): HUD_X and SCREEN_SCALE_X are the same value under two names, ours and Android's; use Android's.
The follow-up to 2026-11-23-0640-def-strcasecmp-and-the-screen-scales-in-one-place.md (#3909), which put both pairs
in skeleton.h.

**Done:**
- hud.cpp, Radar.cpp, darkel.cpp and Main.cpp read `SCREEN_SCALE_X`/`SCREEN_SCALE_Y` where they read `HUD_X`/`HUD_Y`:
  419 uses (202 `HUD_X`, 217 `HUD_Y`; hud.cpp 334, Radar.cpp 66, darkel.cpp 11, Main.cpp 8). def's 238 (198 and 40)
  was about the number of hud.cpp's and Radar.cpp's lines that use them (200 and 39), not the uses. `HUD_X`/`HUD_Y`
  are gone from skeleton.h, and no other token in src/ contains either name.
- The lines the rename made longer than 120 columns are left as they are: line layout comes from the autoformatter later
  (CONTRIBUTING.md), and a rename stays mechanical.
- docs/decompiling.md, the six docs/symptoms entries that named the macros and tools/line-diff-fixup.py's docstring
  now say `SCREEN_SCALE_X`/`SCREEN_SCALE_Y`, with the macro body as skeleton.h has it now and skeleton.h as its home.
  The journal entries keep the old names: they record what was done then.

**The two bodies were not token for token the same.** For both axes the difference is the same one cast:

```cpp
#define HUD_X(a)          ((a) * (RsGlobal.screenWidth / 640.0f))
#define SCREEN_SCALE_X(a) ((a) * ((float)RsGlobal.screenWidth / 640.0f))
#define HUD_Y(a)          ((a) * (RsGlobal.screenHeight / 448.0f))
#define SCREEN_SCALE_Y(a) ((a) * ((float)RsGlobal.screenHeight / 448.0f))
```

The brackets match token for token. The only difference is the `(float)`, and it makes no difference to the code: `screenWidth`
is an RwInt32, and the usual arithmetic conversions turn an int divided by a float into the same int-to-float conversion
the cast writes (`fild`). HUD_Y differs from SCREEN_SCALE_Y the same way HUD_X differs from SCREEN_SCALE_X, and in no
other way. So both pairs were renamed, and the bytes confirm it: both exes still match, and `try-func.py --all` has
0 failed.

**Android at the same sites:** its hud.cpp, Radar.cpp, darkel.cpp and Main.cpp use no macro at all. They write the
scale out, mostly in its own order (`RsGlobal.screenWidth / 640.0f * 20.0f`, `RsGlobal.screenHeight / 448.0f * 64.0f`),
sometimes bracketed after the operand (`adjuster * (RsGlobal.screenHeight / 448.0f)`, hud.cpp 207). Its macros of this
family are PostEffects.cpp's `SCREEN_SCALE_X(a)`/`SCREEN_SCALE_Y(a)` (operand last, `(float)` written),
AdjustableHUD.cpp's mobile `SCREEN_SCALE_X`/`SCREEN_SCALE_Y`/`SCREEN_SCALE_SIZE` without arguments (the X one takes off
a 30-pixel widescreen margin), and MobileMenu.cpp's `SCREEN_WIDTH`/`SCREEN_HEIGHT`. There is no SCREEN_SCALE_FROM_RIGHT
or similar. Nothing beyond the rename was changed.

**Gates:** build.py `matches` (23343eaae1b8ec10..., patched exe = config/gta_sa_patched.sha256), `try-func.py --all`
0 failed, `build.py --nonmatching --link-only` built, check-relocation.py 0 unexplained, `link7.py --nonmatching --check`
0, `gen-ide.py --check` and `check-build-tools.py` clean.
