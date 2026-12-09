# 2026-11-12: FAKEMATCH cleanup in game code with the logging compiler (fm1)

**Done**
- Compiled every src/Game file with a FAKEMATCH tag (117) under `tools/logging-cl.py` and listed each tagged function's
  constant temporaries, to find tags that are really a symbol's mod-64 window. I found none: most tagged functions
  have no unused symbol temporary, and of the register or slot tags I looked into, #2035 and #1814 have one (nothing
  to cross) and #677's three don't move (its swap is the allocator priority below). The extra-local and bracket tags
  are mostly x87 operand orders, which the windows don't decide.
- `CPlantMgr::ReloadConfig` (5dd780, #636): untagged. The original stores both loops' `i == 0` links to fixed addresses,
  which only an if/else storing through the array gives, and the next link at `[i * 54h + m_LocTrisTab + 4Ch]` beside
  pLocTri's register; the second loop's other fields now take Android's `pEntry` (same bytes).
- `CSkidmarks::Update` (7205c0, half of #583): untagged. The first NumPoints test is scheduled above the `Status = 2`
  store and the second is a compare of its own, which only `aSkidmarks[C]` then `pSkidmark` give; Android's DWARF has the
  pSkidmark its text leaves unused. RegisterOne's Recip local (the other half) is untouched.
- Measured and commented, not closed: #1712 (the original has pos as a pointer of its own, but an inline would do that
  too), #2035 (eight loop forms, 19-42 bytes; the allocator log shows the counter's priority is what the global read
  three times lowers), #677 (the store in both arms takes pTempBuffer's priority from 36 to 34, under rt's), #1814
  (`CVector pedToTarget; pedToTarget = ...` at Android's place matches, but it's a split), GetClockTime (#1766), #1684,
  #2055, #1622, #1790.

**Learned**
- docs/symptoms/2026-11-12-2021-how-a-store-or-read-is-addressed-says-which-name-the-source-used.md
- The allocator log settles "the store in both arms" kind of tag quickly: compare the two forms' `prio` lines, and the
  one block that differs is what the natural form has to supply.

**Next:** #779's pGarage locals have the same pointer evidence as #1712, and the same limit (an inline accessor).
