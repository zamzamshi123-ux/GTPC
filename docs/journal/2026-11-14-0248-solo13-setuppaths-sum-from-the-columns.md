# 2026-11-14: solo13, InteriorGroup_c::SetupPaths's written-out sum from the original's columns

**Done.** Continued the pass of 2026-11-14-0243 (the game FAKEMATCH tags opened since 2026-11-12, against libGTASA.so's
DWARF and line table). #2159 (`InteriorGroup_c::SetupPaths`, 595590): the original's line for `distSq`
(InteriorGroup.cpp:942) has its multiplies and adds at their own columns, one operator every 7 columns (27, 34, 41, 48),
which is `vec.x*vec.x + vec.y*vec.y + vec.z*vec.z` written out with no bracket. RwV3dDotProduct would leave all of them at
the macro's column. Untagged; closes #2159.

**Learned.** A macro's expansion has one column, an inline function its header's lines, and a written-out expression one
column per operator (docs/symptoms/2026-11-14-0248-*). That settles "macro or written out" tags whenever the mobile build
has the line.

**Android differs.** Android's text has `RwV3dDotProduct(&vec, &vec)` where the original wrote the sum out.

**Next.** The same reading for the other tags that swap a macro for its expansion, in game code.
