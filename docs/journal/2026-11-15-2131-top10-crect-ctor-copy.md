# 2026-11-15: 404a10 is CRect's default constructor (top10)

**Done:** placed the asm stub 404a10 as `??0CRect@@QAE@XZ`, emitted by IplStore.cpp through LoadIplBoundingBox's unused
local `CRect rect;` (libGTASA's DWARF: IplStore.cpp:425, between pIplDef and pEntity; Android's text leaves it out).
Renamed ColAccel's two copies: 5b3160 is `??0IplDef@@QAE@XZ` and 5b3180 `??0CColDefAccelItem@@QAE@XZ` (they were
CRect's and IplDef's). The other top-10 targets (4cc970, 41da30, 45d060, 45d760, 72cae0) were matched or claimed by
Almamu's agents within the last six hours, so I left them alone.

**Learned:** the exe has exactly three copies of these bytes (404a10, 5b3160, 5b3180). entryexits, Entity, Camera,
Physical, Radar and others all construct a CRect before ColAccel in link order, so ColAccel can't hold CRect's copy; the
first in link order is IplStore's. A dead local still emits its constructor's COMDAT with no code change
(symptom 2026-11-15-2131).
