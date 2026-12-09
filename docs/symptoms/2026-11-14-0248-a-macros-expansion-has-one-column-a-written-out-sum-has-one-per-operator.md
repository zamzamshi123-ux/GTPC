# A macro's expansion has one column in the line table; a written-out expression has one per operator

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: tools

**Symptom:** a tag replaces an SDK macro Android uses with the expression written out, because the macro's brackets give
cl another operand order: `InteriorGroup_c::SetupPaths` (595590, #2159) sums `vec.x * vec.x + vec.y * vec.y + vec.z *
vec.z` where Android has `RwV3dDotProduct(&vec, &vec)`, whose `(x*x + y*y) + z*z` makes cl sum y, x, z.

**Try:** read the row's columns in libGTASA.so (`tools/lines.py ... --cols` in ../gtasa-android). r15c clang gives every
instruction of a macro's expansion the column of the macro's name, and an inline function's its header's lines, while a
written-out expression has each multiply and add at its own operator. Checked on a scratch file: the same three products
written out give columns 23/30/37/44/51 on their line; through a `DOTM(&vec, &vec)` macro all three rows are at 18.

595590's mobile copy has `distSq` on InteriorGroup.cpp:942 with the multiplies at 27 and 41 and the adds at 34 and 48: one
operator every 7 columns, exactly `vec.x*vec.x + vec.y*vec.y + vec.z*vec.z` with no bracket (a bracket round the first two
terms would put the second add at 49). So the original wrote the sum out, and the tag came off.
