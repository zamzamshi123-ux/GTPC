# 2026-11-12: third pass over close game drafts with statement-level batch variants (gp3d)

21 cl 13 game drafts (even ranks 62-120 of the 40-1500-byte list, minus those gp3a/gp3b listed). Each draft went through
gp3b's batch generator: sinks and hoists into arms, break/return, tail merges in and out, `T x; x = e;`, case splits,
if/else flips, lone-call brackets, valued-locals probes, then greedy rounds with adjacent swaps and statement moves.
Scores are nd.py's normalised instruction counts.

**Matched**
- `CAEDoorAudioEntity::PlayDoorSound` (4dc6d0): the position set before `bFrontend = true`.
- `CAEVehicleAudioEntity::Initialise` (4f7670): the dummy bank set first in every case.

**Closer**
- `CAEBankLoader::readAudioStreams` (4dfe30): 117 to 19.
- `CHud::DrawMissionTimers` (58b180): 173 to 105 in place (the counter test turned round).
- `CFont::ProcessCurrentString` (71a220): 76 to 61.

**Learned**
- docs/symptoms/2026-11-12-1446-independent-store-order-decides-tail-merging-and-registers.md
- Batch scores can disagree with the function compiled in place. For drafts with function statics (578d60) or inlining
  context (745920), confirm a batch improvement with an in-place try-func before keeping it.

**Left**
- The other 16 drafts are unchanged. Their comments say what was tried.
