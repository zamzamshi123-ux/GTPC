# 2026-11-10: CCarAI::AddPoliceCarOccupants

**Done:** `CCarAI::AddPoliceCarOccupants` (41c070, #24) matches, from Android's source. Its first bytes are in
`config/rewritten.csv` (patched, 41c070-41c076), but they came out the same as cl's, so it's accepted, not equivalent.

**Learned:** the wanted-level tests are `> 1` and `> 2`, not Android's `>= 2` and `>= 3`: the original loads the level and
compares with 1 and 2. `CPlayerPed::GetWantedLevel` is inlined at the first test and called (41be60) at the second, from
the same source. The accept wrote an alias for it to the address's other label, which broke the non-matching link (in
docs/symptoms).

**Next:** `UpdateCarAI` (41da30, 11632 bytes) is the last big one in carai.cpp outside SalihOPP's eight.
