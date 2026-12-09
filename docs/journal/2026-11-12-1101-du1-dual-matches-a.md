# Rewritten functions in Game/A* to Game/M*, dual (du1, batch a)

**Done:** listed the functions of config/rewritten.csv in units Game/A* to Game/M* (config/functions.csv's unit, Audio
left out) that are still asm or drafts: 57. Only 12 have a row in config/steam.csv, so only those can be dual (one of
them only `light`). Of them:

- `CColStore::GetBoundingBox` (410800) was a draft from #770 that was never recorded. With its `#ifdef` taken away it's
  equivalent with cl 13 (the pool's `[index + flags]`) and VC10 gives Steam's 41b590 (`likely`): recorded as dual.
- `COnscreenTimer::ProcessForDisplay` (44cc20) matches outright with cl 13, and VC10 gives Steam's 4503a0 (`certain`),
  once the counters are walked with a stepping pointer instead of `&CounterEntry[loop]` (symptom 1101). Accepted as
  matching, as cl 13 gives the compact exe's bytes byte for byte.

**Learned:** the stepping pointer keeps the two induction pointers both originals have (symptom 1101). Two compilers
agreeing on the form is the evidence that it's the original's and Android's index is the rewrite.

**Decided:** left these, each with its reason:

- `CPlayerPedData::operator=` (45c4b0): VC10 already gives Steam's 460b10 (`likely`) from the draft, but the compact exe's
  bytes are the crack's nopped SecuROM check: bits 0 to 8 of the bit field copy at 0x34 are gone and an unset `esi` is
  read, so no source can be equivalent to them.
- `CTheScripts::ReadObjectNamesFromScript` (486720): VC10 gives Steam's 48bc30 (`certain`); cl 13 still loads JumpTo in
  eax and reads through the pointer where the original uses ecx and `[ecx + ScriptSpace + 8]` first. Moving JumpTo's
  declaration, or 1 to 50 declarations ahead of the file, doesn't change it, so it isn't a symbol-number tie.
- `CEffectUserList::AddUserByType` (492cb0, script9.cpp's copy): both compilers put `i` in eax and the flag in dl where
  both originals have edx and al. Declaration order, a `for`, `uint8`/`uint32` types, `== false` first and split
  declarations don't change that, nor do declarations ahead of the file.
- Claimed elsewhere: `sub_40fc80` (#1910, open), `sub_41ca50` (SalihOPP's eight in #24), `dummy_421120` and
  `JoinCarWithRoadSystem` (zsrv's #27; the latter's pair is only `light`), and script11.cpp's three (zyqvolt's #60).
- The other 45 have no row in config/steam.csv, which this agent doesn't change.

**Next:** du2 has the units from Game/N* on. Other drafts with an `&Array[loop]` pointer at the top of a loop may want the
stepping pointer too.
