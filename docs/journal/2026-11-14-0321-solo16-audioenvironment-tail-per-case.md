# 2026-11-14: GetPositionRelativeToCamera's tail is written out in each case (solo16)

**Done:** `CAEAudioEnvironment::GetPositionRelativeToCamera` (4d80b0, #112) matches. It had been a draft through about
ten passes (statement generators, triage, frame and x87 notes). solo16 read the drafts skipped as zyqvolt's files against
the original's DWARF (solo11's depth/inline scanners plus `locals.py`), ranked by the masked diff.

**Learned:** the original's inlined calls put the translation and the dot products between the first case and the
default case's local, so each case does the tail itself, and r15c merged the second copy away keeping the first's lines
(docs/symptoms/2026-11-14-0321-*). The line gaps round the player test also gave its arm order.

**Decided:** kept Android's names and constants; the default case loses its braces, as pPlayer's block in the DWARF is the
switch's.

**Next:** the other drafts in these files; several (StencilShadows.cpp, AEBankLoader's two, AEWMADecoder, AudioFileQT) have
no Android counterpart, so this method doesn't reach them.
