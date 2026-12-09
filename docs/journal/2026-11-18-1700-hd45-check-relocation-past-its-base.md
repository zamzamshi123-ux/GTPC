# 2026-11-18: hd45, check-relocation.py and pointers past their base section (#3169)

**Done:** `check-relocation.py` explains a pointer that runs past the section of the symbol it was built from by that
symbol's shift: the one the address is in or one within 0x100 bytes of it, or 0x1000 for an indexed memory operand's
displacement (decoded from the bytes before it). 54 unexplained bytes on main, 0 now; the address-like values that
didn't move are the same 108 as before.

**Learned:**
- 582806 (`cmp esi, 8d0920` in 5827d0) is a loop's end: `RadarBlipSpriteFilenames` (8d0720, 0x40 entries of 8 bytes)
  ends where Radar.cpp's placed `.d8d0920` (`CRadar::m_radarRect`) starts, so the end moved with the padding before
  Radar's section instead of with the array.
- Three more kinds were behind the 13 left after the first reach: `[eax*4 + 8abc70]` (4d9cd9) is built from the
  section at 8ac15c, `[edi*4 + 96a60c]` and `[edi*4 + 96a600]` (55b528, `edi` less 0x14b after) from
  `CGangWars::GangRatingStrength` (96ab2c), and `[ecx*2 + b724de]` (744109, 7445e7) from `CPad::TempKeyState`
  (b72cb0): an index with a constant taken off it, up to 0x7d2 bytes before its array.

**Next:** nothing for this check; `.bss`'s order key (#2746).
