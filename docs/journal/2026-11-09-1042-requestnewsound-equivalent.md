# 2026-11-09: CAESoundManager::RequestNewSound as equivalent (#131)

**Done:** `RequestNewSound` (4efb10) was a draft one byte off: the loop's test has `[ecx + eax + 0x5c]` in the
original and `[eax + ecx + 0x5c]` from cl. That byte is in the range `config/rewritten.csv` lists as patched by the crack
(4efb1a-4efb20), so the draft came out of its `#ifdef` and is recorded with `--equivalent`; the asm stays what's
linked.

**Learned:** a quick pass over the game's drafts with `/DNONMATCHING` (stopped after the first 45, in source order)
showed several more one-byte drafts; any whose byte falls in a rewritten range may be equivalent in the same way, e.g.
the 1-byte ones in IplStore.cpp (#7) and Building.cpp (#3), not checked here.

**Left:** #131's `Service` and `GetRelativePlaybackFrequencyWithDoppler` drafts and `sub_4ef480`, as before.
