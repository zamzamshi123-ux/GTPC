# A zero gap in a file's `.data` can be cl's padding ahead of an 8-aligned array, once everything ahead of it is defined

Family: data

**Symptom:** a file's own `.data` reorders into the original's order but for a few zero bytes in the middle that no
definition gives. A `= 0` global can't fill them, as cl puts an all-zero object in `.bss`, so the zeros look like part
of an initialised object nobody can name. specialfx.cpp's 8d5d88-8d5e44 (dat14, 2026-11-21): m_colDiamond,
TrafficLightsSide, TrafficLightsUp, TrafficLightIndices, 4 zeros at 8d5dd4, Screens8Track, MirrorIndex. dat14 tried
the order without m_colDiamond, which needed a header change, and got no gap.

**Why:** cl 13 put Screens8Track (`CScreenDefinition[2]`, 0x60 bytes of floats) on an 8-byte boundary, and the file's
`.data` section is 8-aligned. The smaller arrays ahead of it stay 4-aligned. Without m_colDiamond, TrafficLightIndices
ends at +0x48, which is already a multiple of 8, so no padding shows. With m_colDiamond's 4 bytes defined first, it ends
at +0x4c, and cl pads 4 zeros to +0x50: the original's 0xbc bytes exactly.

**Try:** before calling a gap of fewer than 8 zero bytes an unnamed object, define everything ahead of it, the parts a
header change or a payment would bring too (in a scratch tree if need be), and compile the file. List its `.data` with
offsets (coff.Object over build.compile_source's object, as in guid's 2026-11-23-0222). If the gap's end is 8-aligned
in the section and the next object is a large array or a struct, the gap is alignment.
