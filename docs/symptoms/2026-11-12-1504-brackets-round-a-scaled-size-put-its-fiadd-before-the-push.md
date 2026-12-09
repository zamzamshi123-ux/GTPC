# Brackets round a scaled size put its sum's fiadd ahead of the argument pushes

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: floats

**Symptom:** in `half + k * (screen / 448.0f)`, with `half` an `int` (`RsGlobal.screenHeight / 2`), the original does
`fmul k; mov [esp + t], eax; fiadd [esp + t]` before pushing the call's arguments (or with one `lea` between), and cl
pushes the first argument first: `fmul k; mov [esp + t], eax; lea edx, ...; push edx; fiadd [esp + t + 4]`. Two to
three instructions move per sum. `Render2dStuff` (53e230, #161) was 27 bytes off that way, in its three
`screen / 2 + 170.0f * scale` sums. The integer side (`cdq; sub; sar; mov`) is the same in both.

**Cause:** brackets round the product, `half + (k * (screen / 448.0f))`, as a scale macro's body gives them:

```cpp
#define SCREEN_SCALE_Y(a) ((a) * ((float)RsGlobal.screenHeight / 448.0f))
CSprite2d::DrawRect(CRect(0.0f, RsGlobal.screenHeight / 2 + SCREEN_SCALE_Y(170.0f), RsGlobal.screenWidth, RsGlobal.screenHeight), black);
```

The function matched with the six scaled sizes written through skeleton.h's `SCREEN_SCALE_X`/`SCREEN_SCALE_Y` (the subtractions were already
the original's and stay so). Measured in a scratch file with cl 13.00.9466 at `/O2 /Gy /GX /MT`, four `DrawRect` calls
of `CRect` temporaries: without the brackets each `fiadd` follows a push; with them it follows its store, as in the
original. Unchanged without the brackets: `/G3` to `/G7` and `/GB`, the call's parameters the other way round, a named
`CRect`, `(float)` on the half, `(Gl.H / 2 + 0)`, the half as an inline function, `170.0` as a double (which keeps a
`qword` constant and turns the `fiadd` into `fild; faddp`) and the scale as an inline function (which folds the two
constants).

**Try:** where a screen-scaled size is added to or subtracted from something and the original's x87 op on it sits a
few instructions earlier than yours, write the size through the file's scale macro, or add one as hud.cpp has it. In a
macro's own body the brackets are the natural form, as every caller gets them; written out by hand they'd be a
FAKEMATCH (#1766).
