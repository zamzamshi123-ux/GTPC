# CFont::PrintChar

Part of #304: `CFont::PrintChar` (`718a10`) matches, written from the asm, as PC's has no Japanese, Korean or Russian branch.

- It clips against the screen's edges (`y < 0`, `x < 0`) where Android's clips against the character's size.
- Its style test is `if (Style == 0 || Style == 1)`, a 16-bit compare, where Android has a `switch` with style 2 among its cases.
- `GetRenderedCharacterWidth` is called, not inlined, as the asm's `_getCharacterWidth` at `718770` is that function.
- Each glyph rectangle is a named local in its block, so they share one slot (new symptom file).
- The half heights need their constant on the left (`0.5f * (ScaleY * 32.0f)`), a FAKEMATCH (#1143), as Android's form
  folds the two multiplies into one by 16.

`RenderString` and `ProcessCurrentString` weren't tried, and are released on the issue.
