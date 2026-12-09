# CClouds::RenderBottomFromHeight is a draft, 366 bytes off

clouds.cpp's last named function in asm (#226, 7154b0, 2704 bytes), translated from Android's. This build's differs:
the clouds' colour is the time cycle's fluffy bottom colour unscaled (Android's is 3/4 of it, which is what zsrv's
comment on the issue saw), the alpha is the cloud alpha unscaled (no 2/3), the first loop draws 28 clouds and not 16,
and every read of the random array is modulo 80, as `RandomArray[(i + 6) % 80]`. The random array (8d5658) and the
two fluffy cloud tables (8d5818 for X, 8d57a0 for Y) are in `.data`, so they're defined without `const`, Android's
values matching the data. They're under `#ifdef NONMATCHING` with the draft, and their aliases, with the wind shift
static's (c6e954), are in clouds.csv by hand, as `--draft` writes none for statics.

What brought it from about 1186 bytes to 366: `MIN(255.0f, c)` for the highlights (the original loads 255 first),
the literal `190.0f` in the height lift (with `LayerTopHeight` cl subtracts the 10 first, in either order), the first
loop's `Coors` assigned from a `CVector` temporary (the original builds it at esp+3c and copies it), the height alpha
as an if/else, and the offsets as two floats: as `CVector`s (or `RwV3d`s) they stay in memory and the frame grows to
0x54.

What's left is all in the first loop's vertices and the frame: the original keeps both offsets on the x87 stack, where
this spills `Offset1` to esp+2c, the slot the original gives `i + 2`, so the frame is 4 bytes bigger and the slots after
it move. The draft's comment has the details and what didn't change it. The sprite loop matches but for those offsets.
