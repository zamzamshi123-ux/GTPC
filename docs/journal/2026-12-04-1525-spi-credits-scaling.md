# 2026-12-04: the credits scale to the resolution (GTA_FIXES, from SilentPatch, spI, #5007)

**Done.** SilentPatch's "credits now scale to resolution correctly" (with its two parts: the shadow's offset scaled too,
and the lines no longer cut off early at the bottom; SilentPatch for GTA SA, MIT, by Silent, used with his permission),
rewritten as plain source under `GTA_FIXES` in `CCredits::PrintCreditText` and `CCredits::RenderCredits`
(credits_overlay.cpp).

**Cause, in our source.** `PrintCreditText` works in screen pixels: a line's y is `screenHeight + PixelsDown + 20 -
PixelsScrolled`, its font scale is `CREDIT_TEXT_SCALE` (1.1) or `CREDIT_SMALL_SCALE` unscaled, the lines are 20 and 25
of these apart, the roll moves one pixel every 23 ms, and the text is printed one pixel up and left of its black shadow.
Those numbers are made for the 640 x 448 screen that the HUD's are, so at 1920 x 1080 the text is a third of its size
and the lines are packed together, and the roll, a pixel at a time across 1080 pixels, takes much longer to cross the
screen. Only the centring width (`SetCentreSize(screenWidth * 0.92)`) scales. A line is drawn only between 20 pixels
from the top and 20 above the bottom, so lines appear out of nothing above the bottom edge.

**The change.** Under `#if defined(GTA_FIXES)`: the lines are laid out on the 640 x 448 screen (`DEFAULT_HUD_HEIGHT` in
place of `screenHeight`, in `PrintCreditText` and in `RenderCredits`' end test) and scaled when printed: the font scale
by `SCALE_HUD_X`/`SCALE_HUD_Y`, the y by `HUD_Y`, the text's offset from its shadow by `HUD_MULT_X` and `HUD_MULT_Y`. A
line is drawn from 20 under the bottom edge until 1 from the top, as SilentPatch has it, so it scrolls in and out of the
screen. At 640 x 448 the credits look as before but for those margins.

**Next.** The other resolution scaling groups of #5007's Visuals list (HUD and sprites, the menu map, post effects).
