# A `break` inside the arm decides which case keeps a shared tail call

Folded into docs/decompiling.md#the-block-layout on 2026-11-14.

Family: flow

**Symptom:** several cases of a switch end in the same tail call (`FinishedPlayingScannerDialogue()`), and the original
keeps the LAST case's copy at the top of that case (`test cl, cl; je` over it) while every other case jumps to it. cl
keeps an earlier case's copy instead and the last case jumps forward to it. Seen in
`CAEPoliceScannerAudioEntity::Service` (4e7630): with Android's else-if arms the block-layout log shows `merge tail n=1
lines 169-169 ... -> L79057@157`, the waiting-to-play case's copy kept; every return-for-break form and all 24 case
orders had been tried before.

**Try:** change how each arm reaches the switch's end. An arm written `if (stop) { F(); break; }` jumps straight to the
switch's end label; an if/else arm jumps to its `if`'s end label first, and those jumps are moved onto the switch's end
label later, which puts them at the front of its list (cross-jumping keeps the first of a pair in that list). With both
stop tests as `{ F(); break; }` and the loading case's two tests joined by `||` (one copy instead of two), the log shows
`-> L79053@171`, the last case's copy, and 4e7630 matched; either change alone kept another copy. When copies of a tail
are in different cases, read the `merge tail` lines and try `break`/`return` inside the arms, and `||` to fold two
copies into one, one case at a time.
