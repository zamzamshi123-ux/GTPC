# 2026-11-12: swap/move sweep over the drafts pass 3 a and c left unchanged (swp)

**Done**
- Ran gp3b's `gen.py` with its `swap` and `move` generators (plus the others) over 32 drafts that #1991 (gp3a) and #2001
  (gp3c) left unchanged or only closer, which those passes ran without `swap`/`move`. One greedy round per draft, every
  kept variant read, and closer ones checked with an in-place try-func.
- Matched `CAEPedSpeechAudioEntity::GetCurrentCJMood` (4e53b0), 67 normalised instructions to a match. The `move`
  generator pointed at it: deleting `nMood = MOOD_CR;` before the switch (a move that changes meaning) scored 39. The
  fix was in hand variants after that: the fallback in the switch's `default:`, the case bodies in the original's layout
  order, the base mood set in each arm of the mission-passed test, and brackets round `GetStatValue(FAT) - unk_8c8104`.
- Closer: `_rxD3D9VideoMemoryRasterListRestore` (4cc970) 14 -> 10 (next read after the raster), `sub_4cc5c0` 29 -> 20
  in place (cFlags after the format, one depth store, the A4R4G4B4 test the positive way round).
- Every other draft got a note saying what the sweep found.

**Learned**
- docs/symptoms/2026-11-12-1823-mov-eax-for-a-short-return-means-a-local.md.
- Most closer `move` variants changed meaning (a read moved before the call that sets it, an init moved to the end, a
  statement moved past `break`, calls reordered). The original's call order is fixed in the asm, so a move across a call
  is only worth trying when the asm has the store on that side.
- A meaning-changing winner can still say where the difference is: 4e53b0's pointed at the switch's fallback.
- The batch score can disagree with the function in place: 70c750's swap scored 19 -> 12 in the batch and 45 -> 104
  bytes in place (it reads the sun vector in another order).
- nd.py-style scores ignore branch targets, so a draft off only in which copy of a merged tail is kept (4e1180) scores
  0. `helpers/swp/g2.py` with `BRT=1` adds a third score counting jump targets; it found nothing for 4e1180, 63a690 and
  62e540, but it's there for such drafts.

**Next**
- Weapon.cpp's 73d1e0 uses Magnitude(); re-check it once #2019 (Magnitude in Vector.h) lands.
