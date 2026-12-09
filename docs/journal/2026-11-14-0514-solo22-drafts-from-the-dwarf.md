# 2026-11-14: solo22, game drafts read against the original's DWARF

**Done:** after the logging compiler's fix (#2402), went through the free game drafts between about 40 and 150
masked differences with `../gtasa-android/tools/locals.py` and `lines.py --cols`. Two moved:
- `CAnimManager::LoadAnimFile` (4d47f0): two `pAnimBlock`s and the ANP2/ANP3 path returning with its own copy of the
  tail, as the DWARF and Android have them (symptom 2026-11-14-0514): 1003 bytes to 615, 71 instructions by shape to
  48, the old format matching but for relocations. Still a draft, compiled in the matching build as before.
- `CHud::DrawRadar` (58a330): the loop index as the DWARF's int32: 1085 bytes to 1023, 62 to 45.
Read only, with a note: `CShadows::RenderStoredShadows` (70a960): the original's water pass took about 238 lines
(1768 to 2006 in libGTASA's line table, compiled out there), and four corner forms tried with the count as it is now.
Read only, unchanged, released: 606ba0 (the DWARF has the draft's structure; the inline verdict is cl's), 5d9900
(Android's is OpenGL), 5dad00 (locals and lines are the draft's), 6669d0 (the line table's call layout doesn't decide
the y store).

**Skipped:** WaterLevel.cpp (#287, zyqvolt's), Events.cpp, the audio units, Vehicle.cpp and carai.cpp (held by
others), RenderWare, and the rewritten (R) rows of solo19's ranking.

**Next:** 4d47f0's scratch turn after the ANP3 reads and new's result in esi; 58a330's ATan2 arguments stored ahead
of the vector constructor.
