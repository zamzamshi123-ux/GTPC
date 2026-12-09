# 2026-11-14: getpos3, CPlaceable::GetPosition as the original's if/return after the class

From main at b57f109a7 (with #2513 and #2516), merged with getpos2's branch `game-getposition-switch-b-zsrv`
(getpos's WIP and its notes, docs/journal/2026-11-14-1704-* and 2026-11-14-1806-*).

**Done**
- `Placeable.h` declares `GetPosition()` in the class and defines it after it, as libGTASA's rows show:
  `if (m_pMat) return m_pMat->GetTranslate(); return m_transform.GetTranslate();`. Every function it flipped matches
  again (the table in 2026-11-14-1704-*, fixes from getpos's WIP): Android's restored locals, direct returns,
  argument orders and one-line dot products.
- 6f86a0 `CTrain::ProcessControl`, the one that blocked it, matches with #2513's two bracketed `MagnitudeSqr()` reads
  (landed on main meanwhile; this branch had applied the same hunk before).
- 512b10 `CCam::Process_AttachedCam` comes out of NONMATCHING: its two x terms are the original's under the switch.
- FAKEMATCH tags gone: #831, #1270, #1790, #2099, #1684, #2251, #2503's three carai.cpp sites (solo82 tagged them after
  getpos measured the switch), #1328's 422620 half. #2104 is now 15 ints and an increment.
- The six count tags the WIP left as placeholders: 7002d0 goes (TestColPoint's m_vecPosition, symptom 2026-11-14-2039);
  42a630, 53fa70, 5f0360, 7295e0 and 6c7050 keep theirs, under #2518 with what was tried.
- No pads anywhere: main has none since #2502/#2508/#2500, and nothing here needed one.

**Learned**
- A missing inlined entry for a reference getter in libGTASA's DWARF isn't evidence (symptom 2026-11-14-2039).
- `friend class X;` in a header many units include is a name in each of them and moves count-fragile functions
  (49b6a0 failed); an access specifier doesn't.

**Next**
- #2518's five: measure each deciding member's pool slack with idapool's kit (`ida/pool/kit`) before more variants.
