# Steam's VC10 frame shows a temporary where the draft passes a named local

Folded into docs/decompiling.md#dual-matches on 2026-11-15.

Family: locals

**Symptom:** a game draft that isn't in `config/rewritten.csv` (so `config/steam.csv` has no row for it) is a few
bytes off in cl 13, the gap is a symbol-numbering or copy-propagation requirement, and nothing in Android's text or
libGTASA's DWARF backs the extra symbol it needs. Compiled with VC10 the same text gives a frame of a different size
from the Steam exe's copy of the function.

**Why:** VC10 lays out the same source's locals and temporaries in its own way, but an object the source passes by
address still gets a slot of its own. In `CRadar::DrawBlips` (588050) Steam's frame is 0x90 and VC10's from the draft
0x88, and the first `TransformRadarPointToScreenSpace` in Steam takes an 8-byte object of its own, not radarPt's slot:
the original passes a temporary `CVector2D(0.0f, 0.0f)` there, where Android sets radarPt's members first. With the
temporary, VC10 gives Steam's code byte for byte and cl 13 matches too (the temporary takes the inliner's pool as the
numbering requirement asked). In `CAEPedAudioEntity::Service` (4e2ee0) Steam's bike clamp starts `fldz; fsub st(1),
st(0)`: the original computed fRatio as the speed minus 0, so it wasn't a plain copy for cl 13's copy propagation
either (5 masked instructions to 0). `CPedAttractorManager::IsApproachable` (5ea220) matched in libGTASA's DWARF text,
which VC10 also compiles to Steam's bytes, where the draft's written-out sums were 169 bytes off there.

**Try instead:** find the draft's Steam counterpart (between its neighbours' `config/steam.csv` rows, by the closest
VC10 instruction sequence; helpers/steamdr/steamfind.py), compare (helpers/steamdr/dualx.py adds the row for dual.py),
and read the first VC10 difference: a frame of another size, a slot passed by address, a `- 0.0f` or `* 1.0f` that
VC10 keeps. A form that also matches cl 13 is then backed by both builds. A form that cl 13 likes but that takes VC10
off Steam is evidence against it (6e91d0's `if (0)` escape: 939 bytes off Steam; 4e7990's merged and nested returns).
Check first that Steam's copy is the same source: Resolutions (745920), 5d8590 and 629920 were changed for the
re-release.
