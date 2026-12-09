# 2026-11-16: asm11: UpdateVirtualChannels matches with two dead flag blocks; 45d760's last slot measured

**Done.** `CAEBankLoader::UpdateVirtualChannels` (4e0450) matches (FAKEMATCH #2740): asm8's dead block at the top for
the address sum's wrap (#2737), plus `LoopStartOffset *= 2;` before the call and a dead read of `LoopStartOffset` after
it. The read keeps the doubled value a def of `LoopStartOffset`, coloured in `edi`, so the original's `add edi, edi;
push edi` comes out with no scratch pick, and the two stores after it take the original's registers. Neither block
alone is exact (15 bytes without the top one, 9 masked instructions without the read).

`CReplay::ProcessLookAroundCam` (45d760) is unchanged in code (2 bytes). frame-model.py says the product's z can only
share Dir's slot if the busiest slot turned it down for liveness, which no member of it does in ours, or, with z
stored into Dir itself (`Dir *= 0.25f`), only if Forward and Right had 1 and 2 references more; the note is in the
draft's comment.

The six drafts of drafts-odd.txt in config/rewritten.csv that aren't claimed (457410, 4619c0, 4dd4a0, 604500, 6513a0,
68dc60) each differ far outside their patched bytes (466 to 1790 differing lines), so none is equivalent.

**Learned.** docs/symptoms/2026-11-16-0048-*: an in-place doubling the original keeps in the local's register needs the
product to be the local's own def with a later read; with the store dead it's a scratch temporary and an `lea`.

**Next.** 45d760: find what in the original is live across the product's z in the `- CamPos` temporaries' slot.
