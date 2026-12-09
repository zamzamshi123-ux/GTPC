# 2026-11-18: hd58, more of `.data` from source: model indices, cheat hash keys (#2746)

**Done:**
- ModelIndices.cpp defines the model indices (`UInt16 ... = -1`), 164 of them in the original's `.data` order (8cd4f4
  to 8cd782), with the names the header and config/aliases already use (one, 8cd730, nothing refers to: `unk_8cd730`).
  PC's set isn't Android's (173, in another order). `miGrassplant` and `MI_GRASSPLANT` are the same variable: the
  header's `MI_GRASSPLANT` is defined, and the other name stays an alias. PedGroup.cpp's `MI_GANG_DRINK` and
  `MI_GANG_SMOKE` (Android's names) are `#define`d to `miCjBearBottle` and `miCjCiggy`, as TaskGangs.cpp has them:
  try-func.py checks a reference's name against the symbol the map has there, and two C++ names for one variable
  can't both be defined (PedGroup.cpp's functions all still match).
- cheat.cpp defines `CCheat::m_aCheatHashKeys[92]` after `m_aCheatFunctions`: Android's first 92 values are PC's. The
  file's placed `.data` row grows from 368 to 736 bytes.
- TaskCarUtils.cpp's two sections (its `_$S2` and `CCarEnterExit::ms_fPlayerMinQuitTime`) placed by data-rows.py, as
  its drafts are matched now.

**Next:** what's left of `.data` (see the PR): the front end's menu table (8ce040, 0x26a0), the anim group
definitions (8aa5cc), the bone positions (8d13a8), the stats lists (Stats.cpp, count-fragile), the vehicle component
lists and more tables with pointers.
