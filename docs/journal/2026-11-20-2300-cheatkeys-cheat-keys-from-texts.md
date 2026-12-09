# 2026-11-20: cheatkeys, the cheat keys from the cheats' texts

**Done:** `tools/cheat-keys.py` writes `src/Game/Control/CheatKeys.h`, a `CHEAT_KEY_<NAME>` define for each of the 87
cheats with a text, the key being `CKeyGen::GetKey` (JAMCRC) of the text reversed. `CCheat::m_aCheatHashKeys` in
cheat.cpp uses the names, with 0 in its five empty slots (19, 34, 59, 90, 91), the same bytes. The texts are Android's
`m_aCheatStrings` and the names Android's eCheat names without `_CHEAT`, held in the tool, not in the game: PC's exe has
no strings array. `--check` compares a fresh header in memory with the committed one; pure Python, no game files.

**Learned:** Android's `m_aCheatStrings` isn't in the same order as its own (and PC's) `m_aCheatHashKeys`. The strings
have THEGAMBLER at 38 (Android's `THE_GAMBLER_CHEAT`); the hash tables have no slot for it, so from LEANANDMEAN on each
cheat is one slot earlier in the keys than in the strings. PC's eCheat values in cheat.h agree with the keys (SKINNY 38,
ELVISLIVES 39...): they're Android's enum without WEAPON4, the six debug cheats from TIMETRAVEL to SHOWTARGETING, and
THE_GAMBLER. The tool keeps the strings' order and drops THEGAMBLER from the table.
