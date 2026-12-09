# asm8: AddTrace matches with dead flag blocks; two drafts closer

**Done.** `CBulletTraces::AddTrace` (723750) matches, with two dead debug blocks tagged FAKEMATCH #2733. ch22's note had
the requirement: the camera's up and forward rows, which overflow the globals' first pool, needed numbers 16 to 24
pools higher while the dot products' `$T` members stayed put, and the right row needed `y` numbered above `z`. Dead
statements at the top or the end move the rows and the members together; dead statements inside the first loop's body
are copied by the unroller, and each opens one pool ahead of the rows only. A dead read of right.z then right.y
renumbers that row. Six statements in the loop and 60 at the end gave the six sums' orders and the original's bytes.

`CReplay::ProcessLookAroundCam` (45d760) went from 8 masked instructions to 2 with a dead read of CamPos.y and .z
(kept as a marked probe); what's left is one product temporary's frame slot. `CAEBankLoader::UpdateVirtualChannels`
(4e0450) went from 16 to 9 with a dead block that puts the slot offset's and base's late temporaries either side of
the 1024 wrap; not kept, as what's left (`add edi, edi` where cl writes an `lea`) didn't move. Both notes are in the
drafts' comments.

**Learned.** docs/symptoms/2026-11-16-0007-*: a dead block in an unrolled loop's body moves a later pool alone. The
commute lines' term hash (`h(n) = 32n ^ n >> 11`, `h(first) + 2 h(second) + 48`) gave the probes' orders, so a model
of the sums from one log says which numbers to aim for before sweeping.

**Next.** 45d760's last slot is a frame-packing question (which slot the packer tries first for a 2-reference
temporary); 4e0450's `add edi, edi` is the scratch picker's or the coalescer's.
