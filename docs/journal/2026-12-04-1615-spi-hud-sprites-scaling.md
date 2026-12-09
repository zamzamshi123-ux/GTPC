# 2026-12-04: the HUD's sprites and texts scale to the resolution (GTA_FIXES, from SilentPatch, spI, #5007)

**Done.** The HUD and sprites part of SilentPatch's resolution scaling (SilentPatch for GTA SA, MIT, by Silent, used
with his permission; the text box padding contributed there by Wesser), rewritten as plain source under `GTA_FIXES`:
"flare effects now scale to resolution correctly", "heat-seeking missile crosshair and the weapon crosshair shown while
aiming with a gamepad now properly scale to resolution", "mission title and 'Mission Passed' texts now stay on screen
for the same duration, regardless of screen resolution", "the inner padding of the text boxes with a background now
scales to resolution correctly" and "script draws can no longer cause the radio station name text to wrap".

**Causes, in our source.**

- Lens flares: `CCoronas::Render` draws each flare sprite with `RenderBufferedOneXLUSprite2D` at its `FlareDef` size
  (`Size * 4`, and the headlights' spectrum flares at `Size`), in pixels, so at a higher resolution they shrink.
- Crosshairs: `CWeaponEffects::Render` draws the heat-seeker's lock-on (`TARGET_FLIGHT`, four sprites at most 28 by 20
  times `SizeMult`), the gamepad's aiming triangles (radii `5`, `25`, `30` and `20` times the crosshair's scale), the
  co-op arrow to an off-screen target (`TEST_EXTRA_TRI_SIZE`, 15) and the co-op passenger's crosshair and lock-on box
  (10 and `ScaleX`/`ScaleY`) in pixels.
- Mission title and Mission Passed: `CHud::DrawMissionTitle` and `DrawSuccessFailedMessage` keep a cut slide-in's
  `BigMessageX`, which moves 0.3 pixels a millisecond from -60 until it reaches `screenWidth - 20`; only then does the
  show time start. The text isn't drawn at it, so on a wider screen the text just stays longer: at 1920 wide 4.3 s more
  than at 640.
- Text box padding: `CFont::GetTextRect` pads the box round a text (the background `PrintString` draws for a
  text with `SetBackground`, as the help box's and the scripts' boxes, and the menus' `DrawWindowedText`) by
  `FONT_TEXT_RECT_MARGIN`, 4 pixels, at every resolution.
- Radio station name: `CAERadioTrackManager::DisplayRadioStationName` prints the name centred but sets no centre size,
  so it takes the last one set; a script's text draw with a narrow centred box leaves that, and the name wrapped.

**The changes.** Under `#if defined(GTA_FIXES)`: the flares' and the crosshairs' sizes go through
`SCALE_HUD_X`/`SCALE_HUD_Y` (the gamepad's triangles and the co-op arrow by the height alone, `HUD_MULT_Y`, as
SilentPatch has them); the two big messages' slide runs to `DEFAULT_HUD_WIDTH - 20`; `GetTextRect`'s padding is
`SCALE_HUD_X`/`SCALE_HUD_Y(FONT_TEXT_RECT_MARGIN)` (all six sides, where SilentPatch's patch misses the left one of a
right-justified box); `DisplayRadioStationName` sets the centre size to the screen's width. SilentPatch's optional
sliding texts (an INI option) aren't taken: we keep the original's options.

**Not taken.** SilentPatch's "line wraps" also scale `CReplay::Display`'s `SetCentreSize(screenWidth - 20)`; the REPLAY
text is left-aligned, which doesn't use the centre size, so nothing on screen changes with it. The menus' wraps are in
the menu map PR.

**Next.** The menu map, post effects and credits groups are their own PRs.
