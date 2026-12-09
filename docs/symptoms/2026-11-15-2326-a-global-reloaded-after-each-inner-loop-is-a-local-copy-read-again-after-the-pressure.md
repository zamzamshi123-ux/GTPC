# A global reloaded after each inner loop, where the original keeps it, is a local copy read again past the pressure

Family: locals

**Symptom:** the original keeps a global's value (here `_RwD3D9CurrentRasterTarget`) in one callee-saved register
through nested loops, never reloading it, and reloads it from the global only once, after a high-pressure stretch
(an unrolled search) on one path. Ours puts the global in a register too, but reloads it from the global after every
inner loop (`mov ebx, [global]` on the path where the inner loop ran) and reads it from memory in the last loop.

**Why:** cl 13 colours a global's own range by the constant rule (11-15-2150): its uses as an address base count 0
and each load -1, so the range spanning the loops weighs -4 at its turn, is deferred (`memory`), and on the second
turn is cut at the inner loops' pressure kills, a reload on each killed path. A LOCAL copy (`raster = global;` after
the call that kills the global) has its own range, costs 2 per reference and is coloured through the loops. A plain
copy kept to the end is live across the high-pressure stretch and gets spilled to a slot of its own (one more frame
slot, reloaded from the stack); reading it again from the global right after the stretch
(`raster = _RwD3D9CurrentRasterTarget;`) ends the range at its last read before it, which gives the original's one
reload from the global and no slot.

**Try:** the local copy, plus a re-read past the pressure if the original reloads from the global there. In 4caea0
`D3D9RasterClearGeneric` this (with a goto, a volatile read and a two-local numbering pad, FAKEMATCH #2726) took it
from 54 sequence lines to an exact match; without the re-read it was 87 lines off. Read the colour log's `dropped`
line for the global and its piece weights first (ida/constsplit's splithook.py and lineage.py show the cuts).

Where nothing presses on the registers, the copy can be free. dwl (#3788) gave both `drawPlateTextEE`s Android's
`uint8 *pCharset = pLockedCharsetRaster;` (the DWARF's 932 and 1474) in place of reading the file static at each use
(CustomCarPlateMgr.cpp:397, CustomRoadsignMgr.cpp:924), with the same bytes at 6fdd70 and 6feb70 (renderLicenseplateText and renderRoadsignText, which inline them). So when the DWARF
has the copy, try it: it costs nothing where it changes no range, and try-func says which case you're in.
