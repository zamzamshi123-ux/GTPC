# 2026-11-10: CFont::RenderString as a draft

**Done:** `CFont::RenderString` (`719b40`, #304) from Android's source, as a NONMATCHING draft 20 bytes off. PC's text is
8-bit, so Android's room check of 26 characters is 52 bytes here (`&fontBuffer[512] - (end - start + 52)`, the asm's
`0xc7187c`). The products are written `amount * (RsGlobal.screenWidth / 640.0f)`, where Android has
`RsGlobal.screenWidth / 640.0f * amount`: that order is the original's for every call but the edge's fifth.

**Learned:** the drop and edge tests compare the `int8` amounts with `0.0f` (in docs/symptoms). The one difference left is
scheduling: in `RenderString(x + edge, y, ...)` the original loads `RsGlobal.screenWidth` before reloading `y` and pushing the
arguments, and this after. Operand orders, parentheses, float casts and Android's form for the other calls didn't move it,
and unreferenced extern declarations in font.h didn't either.

**Next:** RenderString's declaration stays under `NONMATCHING` in font.h with ProcessCurrentString's. Try declaration order
or a local for that call's x if someone comes back to it.
