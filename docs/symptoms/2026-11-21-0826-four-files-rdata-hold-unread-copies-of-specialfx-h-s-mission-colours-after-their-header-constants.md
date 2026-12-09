# Four files' .rdata hold unread copies of specialfx.h's mission colours, after their header constants

Family: data

**Symptom:** a file's `.rdata` has an unreferenced, 4-aligned colour dword right after its header float constants
(`MAX_HORIZ_MOUSE_ACCEL` and the two after it, 12 bytes). There are exactly four, and each is in a file that writes
the mission colours out as immediates:

| address | file | bytes (r, g, b, a) | what the file does with them |
|---|---|---|---|
| 859f2c | script4.cpp | `ff0000ff` (255, 0, 0, 255) | sphere/marker `PlaceMarkerSet(..., 255, 0, 0, ...)` (script4.cpp:94, :1464) |
| 85a32c, 85a330 | script9.cpp | `ff000020` (255, 0, 0, 32), then `ff0000ff` | checkpoint tubes (PC's alpha is 32, Android's COLMISSIONTUBE 100) and tori (script9.cpp:965) |
| 866968 | Radar.cpp | `ff0000ff` | Draw3dMarkers' contact marker (Radar.cpp:1317) |
| 872680 | Shadows.cpp | `ff0000ff` | RenderIndicatorShadow (Shadows.cpp:2302) |

Android's specialfx.h:165-168 has them as header constants, `static const CRGBA COLMISSIONMARKER(255, 0, 0, 255)`,
ARROW (255, 255, 0, 255), TUBE (255, 0, 0, 100) and TORUS (255, 0, 0, 255). libGTASA's DWARF declares them as
`const CRGBA` header variables (specialfx.h:176-179). cl 13 keeps a namespace-scope `const` aggregate's `.rdata` copy in a unit
that reads it, even when every read folds to an immediate (`return COLMISSIONARROW.red;` compiles to `mov eax, 1` and
still emits `_COLMISSIONARROW` in `CONST`). It drops the copy in a unit that doesn't read it. A `const CRGBA` can't
give these. With PC's out-of-line constructor every including unit would get a `.CRT$XCU` entry calling 7170c0, and
there are none. With an inline one the copy would go to `.data`, not `.rdata`, with an `atexit` stub each
([11-21-0826](2026-11-21-0826-pc-folds-a-colour-global-into-data-only-when-it-isnt-a-crgba-an-inline-crgba-constructor-would-leave-an-atexit-stub-per-object.md)).

**Try:** for #2746: in PC's specialfx.h these are destructor-less `const` aggregates, e.g. `const RwRGBA
COLMISSIONMARKER = {255, 0, 0, 255};`, with PC's own values (the tube's alpha is 32, as script9.cpp's note says). The
four files would read them where they now write the numbers, and each would then emit its copy. script9.cpp reads two,
and the tube's copy comes first. This is a header change in precompiled.h (specialfx.h), with at
least four new symbols ahead of every unit's keys, so it's count-sensitive. It's for the maintainer to measure with
crO's cwpredict/cwprobe and land with his data placement. No ARROW copy (255, 255, 0, 255) shows up anywhere in
`.rdata`, so nothing on PC reads it. Found by crT; it wasn't tried in the tree.
