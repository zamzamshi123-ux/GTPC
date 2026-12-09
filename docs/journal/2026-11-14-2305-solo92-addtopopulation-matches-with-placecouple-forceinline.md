# 2026-11-14: CPopulation::AddToPopulation matches, with PlaceCouple __forceinline (solo92)

**Done:** listed the game's 229 functions left (141 still in asm, 88 drafts) and dropped the claimed ones (Camera.cpp,
the audio units, Events.cpp, carai, script10, Vehicle/Automobile/Collision, Trailer, WaterLevel, Sprite). Of the
rewritten drafts, none differs only where SecuROM re-encoded it: 45c4b0 (`CPlayerPedData::operator=`) is the base's
broken collapse of a sequence, which `--equivalent` can't take (its comment says so already). `AddToPopulation` (614720,
#245) went from 689 masked instructions to a match:

- `__forceinline` on `PlaceCouple`. The draft's notes ruled it out as 1.0 keeps an uncalled out-of-line copy, but cl
  keeps that copy whenever a compiled caller expands the function; it only vanished because the caller was a draft.
  `PlaceCouple` (613d60) still matches, with the tail after the ground test in a block of its own, as the DWARF has
  z, pHitObjects and k (it moves pHitObjects' lifetime away from a CVector temporary's, which was AddToPopulation's last
  frame difference).
- The two early `return false`s as two ifs, the bool tests without `== true`, `bMoreCopsNeeded = true` before the radii,
  `MIN(MaxNumPeds, sum)`, no `MaxNumPeds *= Mult`, the cop types as an if chain, `bGoAhead = true` by default,
  `bCreateBeachToys` set in an if, the rest of the function under `if (ms_nTotalPeds < MaxNumPeds || bMoreCopsNeeded)`
  (libGTASA's lexical block), and `PedInGroup < NumPedsInGroup` tested again inside the loop.
- FAKEMATCH #2529: the latch's `PedInGroup + 1 > NumPedsInGroup || NumPedsInGroup <= 1` and `pPlayer` indexed with
  `CWorld::PlayerInFocus` rather than `PlayerForGeneration`.

**Learned:** docs/symptoms/2026-11-14-2304-* (three): the __forceinline copy, the test libGTASA drops, the `||` early
return that cl lays out at the end.

**Decided:** `WaterLevel.h` is now included where the draft had it (mid-file), not with the others at the top, to leave
the earlier functions' symbol numbers as they were.

**Next:** the rest of the list, smallest first.
