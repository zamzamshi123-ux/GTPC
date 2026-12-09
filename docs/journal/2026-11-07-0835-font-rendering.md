# #304: CFont's buffer rendering

Took what #304's first pull request released. `CFontRenderState`'s generated `operator=` (`718e50`) and the thunk at `71a210` match.
`RenderFontBuffer` is a draft 4 bytes off and `ParseToken` a draft 10 bytes off, each a scheduling difference at one place.

`ParseToken` differs from Android more than the code suggests: PC has no test for a closing `~` first, no `F` token and no special
white for `H`, and its colours are PC's `HudColour` indices (`Y` 11, `P` 7, `l` 5, `W` and `S` 4).

`RenderFontBuffer` stays out of `#ifdef NONMATCHING`, as without a user the matching build wouldn't emit the `operator=`.

Next: `PrintChar`, `RenderString` and `ProcessCurrentString` weren't tried. `PrintChar`'s asm has PS2 symbols through `PS2Sprite` and
no Japanese or Korean branch, so it should be written from the asm rather than from Android.
