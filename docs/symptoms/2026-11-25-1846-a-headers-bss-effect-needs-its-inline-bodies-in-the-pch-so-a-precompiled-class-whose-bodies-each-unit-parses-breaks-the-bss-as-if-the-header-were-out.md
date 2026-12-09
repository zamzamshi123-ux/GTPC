# A header's `.bss` effect needs its inline bodies in the `.pch`, so a precompiled class whose bodies each unit parses breaks the `.bss` as if the header were out

Family: tools

**Symptom:** a unit's `.bss` follows the original's order only while a header is precompiled (Timer.h for Timer.cpp,
Streaming.h for streaming.cpp, tag.h and loadingscreen.h for theirs:
[11-20-0421](2026-11-20-0421-a-real-precompiled-header-frees-header-touched-bss-but-no-header-list-lands-as-the-tree-is.md),
[11-25-1543 (recursive caller)](2026-11-25-1543-a-precompiled-inline-is-expanded-into-a-recursive-caller-where-the-same-body-read-as-text-is-not.md)).
The same header's inlines are what hold callers elsewhere
([11-25-0139 (seventeen units)](2026-11-25-0139-seventeen-units-come-out-in-the-originals-order-only-with-yu-of-an-empty-precompiled-header-so-they-look-built-outside-the-games-header.md)),
so you try to keep the class precompiled and let each unit parse the inline bodies itself.

**Try:** don't split it. pchx (2026-11-25, #3750 comment 7170774523, main 3557cd16f) precompiled Timer.h's class with
its 20 accessors only declared, and had every unit parse their bodies right after the `.pch` (a copy of the tree,
`~/.cache/gtasa-pc/fm/pchx/srcT/`, results `res-declT.full.txt`). Some waits went, as the bodies were now in each unit's
own IL: Matrix.cpp went from 9 out of place to 5, handy.cpp and VehicleAnimGroupData.cpp to 0. But the other units
went from 85 to 106, and Timer.cpp's `.bss` broke, as it does with Timer.h left out of the precompiled header (pch2).
So the `.bss` effect comes from the header's inline bodies being in the `.pch`, not from its class declaration. A header
can't be split into a precompiled declaration and bodies the unit parses, and a header the `.bss` needs precompiled
has its inline bodies precompiled too. Any inline the original called out of line from such a header had its body
somewhere else, which is pch2's rule in the recursive-caller file.

**Issues:** none. It is one of pchx's rule-outs for the 17 units
([11-25-1846 (one axis)](2026-11-25-1846-no-way-of-making-or-using-the-precompiled-header-frees-the-seventeen-units-without-freeing-the-originals-holds-elsewhere-as-both-lie-on-one-axis.md)).
