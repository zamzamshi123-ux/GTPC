# 2026-11-13: CWorld::ProcessLineOfSight matches (ch25)

**Done** (#174, Game/Core/World.cpp)

- `CWorld::ProcessLineOfSight` (56ba00, 5088 bytes) matches. Two changes from ch23's draft (140 differing
  instructions of a sequence diff):
  - the row's `if` back to `nStartX < nEndX`, Android's spelling: 101 left, and 14 with stack slots and padding
    masked, every one of them padding;
  - `LoopYTile` declared in each `for`, Android's text again, in place of one per arm: `fRatio` and the tile loops
    then have the original's two argument slots, and nothing differs.
- Each of the six `if`s over the diagonal's columns was then written the other way alone (`CurrentYTile <
  NextYTile`, `CurrentYTile < LastYTile`): none matches, each over a hundred instructions off. The numerator's second
  pair of brackets is needed too (2 instructions without it), FAKEMATCH #1766 as in GetIsLineOfSightClear.

**Learned** (docs/symptoms/2026-11-13-1445-*, two files)

- ch23's `nEndX > nStartX` was a count artefact: the original's row has `cmp ebp, [mem]; jge` and no entry test in
  either arm, which is `a < b`. Undoing it alone removed every structural difference, the first column's "both
  entry tests" and the row's `mov ebp, [esp+78h]` reload included: those were consequences, not separate forms.
- With the instructions right and only two argument slots swapped, the frame log's reference counts gave the answer
  at once: one `LoopYTile` shared by six loops had 24 references against `fRatio`'s 21 and was offered
  `refEntityPtr`'s dead slot first.
- A sequence diff with `[esp + N]` and padding masked that shows only padding says the control flow is done. That
  mask is worth having in the sequence-diff tool when it's proposed for tools/ (it's `MASK=1` in this session's copy
  of cam4's `sd.py`).

**Decided**

- No tag on the six `if`s: the bytes decide each. For Android (the maintainer's issue to open on
  Almamu/gtasa-android-matching): its Code/Core/World.cpp has `CurrentYTile < NextYTile` in both column loops of
  ProcessLineOfSight and `CurrentYTile < LastYTile` over both last columns, where PC's entry tests say `NextYTile >
  CurrentYTile` and `LastYTile > CurrentYTile`; its compiler gives the same code either way. Its row `if` (`nStartX
  < nEndX`) is right, which takes back ch23's note on that one.

**Next**

- `CWorld::TestForBuildingsOnTopOfEachOther` (563950) is World.cpp's remaining near miss.
