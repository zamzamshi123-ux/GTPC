# 2026-11-15: a fresh ranking of the game drafts; three closer, five read against the exact models (fresh)

**Goal:** rank the game drafts again on origin/main (`tools/rank-drafts.py --part Game`, 80 ranked), leave out the
ones claimed or noted in the last six hours and the ones our running agents hold, and take the closest of the rest,
worklist-10's 4e0450/6669d0/6e1a60/5dad00/4619c0 among them, plus the still-asm copy 6a0590, about half an hour each.

**Changed:**
- 4e0450 CAEBankLoader::UpdateVirtualChannels 37 -> 16 masked: Android's SoundBytes set by an if/else whose arms each
  subtract the sound's BankOffset; `merge hoisted` then gives the original's one address before the test (symptom of
  the same time). Left: the address's sum order (slot + index, then base), a symbol-number question.
- 5dad00 CGrassRenderer::DrawTriPlants 127 -> 79 masked (642 -> 424 bytes): the outer loop as a `while` with TriIdx
  stepped after the three pointers (Android's v1-v3 through pCurrTriPlant). Where the step goes matters: right after
  pCurrTriPlant or in `&triPlants[TriIdx++]` 106, before the far test 81. Left: cl still makes one induction pointer
  and counts the trip down, where the original keeps three pointers and TriIdx counting up.
- 4619c0 CRoadBlocks::CreateRoadBlockBetween2Points stores TowardPlayerUnit x first, as libGTASA's line table has it:
  VC10 19 masked off Steam against 25 with y first (both witnesses agree), cl 13 36 -> 40.

**Notes only:**
- 6669d0 CTaskComplexProstituteSolicit::ControlSubTask (64): the original's frame read from its operands has slots of
  their own for the turn force's x and y differences (stored where defined), which ours keeps on the x87 stack, so the
  4-byte frame gap is the x87 keep-or-spill verdict. AA1's named-argument forms: 65-80.
- 6e1a60 CVehicle::DoVehicleLights (74): in the inlined DoHeadLightEffect(1, ...) copies dotProd's integer range
  (prio 16) is dropped and lightFxId1 (prio 12) takes ebp; the original has no range for lightFxId1 at all. Android's
  forms in DoHeadLightEffect re-measured (74-88, two of them break 6e0a50).
- 71a220 CFont::ProcessCurrentString (45): Details.Centre's split range (prio -38) is coloured into ebx before
  FirstWord (-60); the original needs FirstWord 23 points above it.
- 6a0590 CDoor::RetAxes stays asm. On current main its door.h declaration (+1, the DWARF has it) now passes
  Init_overlay.cpp and Camera.cpp, but fails Stats.cpp (55a780, 1 byte) and shopping.cpp (49b6a0, 4 bytes). Every
  door.h member is in the DWARF; FileLoader.h too. The one member of a header both read that the DWARF lacks is
  Stats.h's PC-only `CStats::m_byteB794D4`; making it a file static would be a count-chosen move, so it wasn't made.

**Learned:** see the symptom. rank-drafts.py's `--show` output is enough to place most differences; `dual.py --diff`
plus helpers/steamw/seq2.py gives VC10's masked count for a draft whose Steam pair is certain.
