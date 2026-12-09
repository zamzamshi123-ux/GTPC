# 2026-11-16: SinTabel/CosTabel in radians: the cosine's bracket is backed, 6e6ef0 is one C2 temporary short (dec5)

**Done:** nothing landed. fxEmitter.cpp's copies 4a1340/4a1360 (`CMaths::SinTabel`/`CosTabel` in radians) stay in
asm. This follows dec4's notes (2026-11-16-2248, #2959) and narrows the second block down to one count.

**The cosine's bracket has evidence.** libGTASA's rows put both bodies' code on Maths.h lines 88 (SinTabel) and 93
(CosTabel), and their columns line up but for one place: the conversion is at column 31 in both, while the product's
`*` and `/` are at 36 and 55 in the sine (CalculateWavesOnlyForCoordinate's rows) and at 37 and 56 in the cosine
(RotateVecAboutVec's). So the cosine has one more character between the conversion and `Arg`: a second `(`. That fits
the bracketed product `(Int32)((Arg * SIN_TABLE_SIZE / TWOPI) + SIN_TABLE_SIZE / 4)`, the form 4a1780 and both copies
match with. The other way to place that `(`, round the whole sum (`((Arg * K / T + Q))`), compiles as the unbracketed
form (4a1780 13 bytes off, 6e6ef0 matching), so it's not that. The ARM code does `vmul` then `vdiv`, so the product is
`Arg * SIN_TABLE_SIZE / TWOPI` as Android writes it, not `Arg * (SIN_TABLE_SIZE / TWOPI)`.

**What turns 6e6ef0's sum round** (logging compiler, `commute` lines of line 915, the shading's factored dot product
`(x + y + z) * 0.577`): pNormal's y and z are read through two C2 temporaries, and a value read through a temporary
pointer ranks by its number modulo 4. On main they are tv459 and tv463 (3 mod 4, rank `c008`, above x's `2008` through
`_pNormal$$1`), so z, y, x, the original's order. With the radians bodies and the bracketed cosine they are tv460 and
tv464 (0 mod 4, rank `0008`), so x comes first. One more temporary anywhere ahead of them (tv461/465) gives the
original's order back: a measuring probe `Mult *= (CWeather::Wavyness * 1.0f);` matched the whole of WaterLevel.cpp
(`try-func.py`, 0 failed), and all three of fxEmitter's checks matched with it. By the ranks, 2 or 3 more should work
too, but only 1 was measured. A probe in the highlight line, after it, was 32 more (a new pool) and changed nothing.

**Natural forms tried for 6e6ef0 with the radians bodies, none moving the temporaries:**
- the shading as libGTASA's rows split it, `*pResultShading = MAX(...)` (line 2609, column 20, the MAX) then
  `*pResultShading = unk_8d3920 + unk_8d3924 * *pResultShading` (line 2621: the `+` at 26 before the `*` at 34, so
  `0.27f + 0.65f * x` on Android): cl keeps both stores, 113 bytes off;
- the same order in one statement, `unk_8d3920 + unk_8d3924 * MAX(...)`: same code, still tv460;
- Android's argument order, `MAX(DotProduct(...), 0.0f)`: tv460;
- without the dead `Shad2 = *pResultHighLight;` read: tv460.
- Android's casts in the header, `(UInt8)(UInt32)(...)`, give `movzx` where the copies have `and eax, 0FFh`;
  `(UInt32)(...) & 0xff` compiles as `(Int32)`.

**RotateVecAboutVec's 10 lines** (307-316, between `s` and `t`) have no rows and no locals, and the function's columns
fit the text with a tab indent and no spaces round the products (`t*axis->x*axis->x`, `vec->x*Ax + ...`), so they are
most likely a comment. Nothing there to change.

**Decided:** left in asm. Landing them would need two FAKEMATCHes, the switch for sprite2d.cpp and an invented
temporary in 6e6ef0, for two 32- and 48-byte copies, and the brief rules out accepting on an invented form here.

**Next:** a natural change to CalculateWavesForCoordinate that adds one IL temporary (or two, or takes one away) ahead
of line 915: check `grep 'commute CWaterLevel::CalculateWavesForCoordinate line 915 add \['` in a logging compile, and
look for tv461/tv465 (or 462/466, 463/467). Then the switch for sprite2d.cpp stays the only tag.
