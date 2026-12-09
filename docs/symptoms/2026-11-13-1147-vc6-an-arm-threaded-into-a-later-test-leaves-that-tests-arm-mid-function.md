# VC6: an arm threaded into a later test's arm leaves that arm in the middle of the function

Folded into docs/decompiling.md#vc6s-block-layout on 2026-11-14.

Family: flow

**Symptom:** a RenderWare draft under VC6 ends an early arm with its own `flag = FALSE; return;` and tests a value
again at the end (`if (alpha >= 0xff) { flag = FALSE; return; } flag = TRUE; ...`), and gets two copies of the clearing
code and the setting code pulled up behind another arm, where the original has one copy of each: the clearing code
right behind the early arm's loops, the last test jumping back to it, and the setting code at the end.
`D3D9Raster24_32LinearSetFromImage` (801390).

**Try:** give the early arm the value instead of the return (`alpha = 0xff;`), start the value where it's declared
(`RwUInt8 alpha = 0;`), and write the last test with the arm the original falls into first:
`if (alpha < 0xff) { flag = TRUE; ... } else { flag = FALSE; }`. VC6 threads the early arm into the `else`, which it
lays out behind that arm (docs/symptoms/2026-11-13-1006-vc6-pulls-*), and the arms that leave the value at 0 jump to
the setting code at the end. The same function wanted its arms in the original's order, the true colour image first
under `depth != 4 && depth != 8`, as `D3D9RasterPalletizedSetFromImage` (800c80) wanted `!= LUM8` first with the
quantised image ahead of the palettised copy: where no flag is threaded, the block order is the source's. Both
matched.

Three smaller things in the two: a loop that reads through one pointer and writes through another steps the source
first (`*dst = palette[*src]; src++; dst++;`; with `*dst++ = palette[*src++]` the two pointers swap registers); a
value read once for two uses is a local in the original (`depth = raster->depth` ahead of `RwImageCreate` and
`1 << depth`); and a format test worked out in each arm is the macro written in each, not a local at the top.
