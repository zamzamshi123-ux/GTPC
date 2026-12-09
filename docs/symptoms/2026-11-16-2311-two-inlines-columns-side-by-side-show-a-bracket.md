# Two related inlines' columns, side by side, show a bracket

Family: tools

**Symptom:** two header inlines with nearly the same body (a sine and a cosine table lookup, a getter and its setter)
need different forms on PC, and the only question is where a bracket goes in one of them, which no test can tell
apart from a FAKEMATCH.

**Try:** read both bodies' rows with `../gtasa-android/tools/lines.py --cols` in any user that inlines each (the
inline's own file and line, as `Maths/Maths.h:88:36`), and line up the columns of the operations they share. A column
that moves by one between them is one more character, and in a lookup body that's a bracket. `CMaths::SinTabel` (line
88) has its conversion at column 31 and `*` and `/` at 36 and 55, while `CosTabel` (93) has the conversion at 31 and
`*` and `/` at 37 and 56: one more `(` before `Arg`, which fits PC's bracketed product
`(Int32)((Arg * SIN_TABLE_SIZE / TWOPI) + SIN_TABLE_SIZE / 4)` (RotateVecAboutVec, 4a1780, matches only with it).
Check the order of operations from the ARM code too: `vmul` then `vdiv` means `Arg * K / T`, not `Arg * (K / T)`,
which clang would fold into one multiply.
