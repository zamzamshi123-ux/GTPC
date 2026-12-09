# 2026-11-13: the frame pass over the drafts, and train.cpp's pad explained (fr1)

**Done:** measured all 200 game drafts (`try-func.py --diff` with `/DNONMATCHING`, both sides lined up again with
stack offsets masked) and read those whose differing lines are the same instruction at another offset with the frame
log (#2154).

- `CPed::ProcessEntityCollision` (5e2530, #23) matches. sp1's form (the landing speed's 2D magnitude kept in fHitGround,
  FAKEMATCH #2163) was one reference off in one slot's sort key; the reference was vecNormal's, from `Normalise()`
  written in each arm of the head-stuck test. Android has it once after the test, which is the same code and one
  reference fewer.
- `CPointLights::GenerateLightsAffectingObject` (6ffbb0, #297) matches: Android's separate float deltas and direction,
  and `Distance / Range` in both arms of the anti-light test (FAKEMATCH #2164).
- `CPathFind::GeneratePedCreationCoors` (44e790, #25) matches: its two swapped spill slots were an operand order,
  which brackets round `TestDist * TestDist` move (FAKEMATCH #1766).
- `CVehicleModelInfo::CreateInstance` (4c9680, #96) stays a draft, with its comment saying what the frame needs
  (a third store to pParentFrame, Android's form) and what's left (the two copies get different scratch registers and
  aren't merged).
- Not frame drafts after all: `CPedAttractorManager::IsApproachable` (5ea220: the z product's operand order, as its
  comment already says; the slots are right), `FireOneInstantHitRound` (73af00: where a `push` and two stores are
  scheduled), `CHud::DrawRadar` (58a330: 114 of its 159 differing lines differ with offsets masked too).
- Left for claims or size: 6a8c00 (Automobile.cpp), 5f5a30 (PedGeometryAnalyser.cpp), 527fa0 and 51b850 (Camera.cpp),
  5f0360, 70fae0, 566140, 5f8900 and 7002d0 (other frame sizes or instructions as well as slots; not read).
- train.cpp's pad (#1204): what ties, and what breaks the tie (docs/symptoms/2026-11-13-0710-a-frame-tie-*).
  Stats.cpp's (#1259) isn't the frame: over 13 counts `CStats::ConstructStatLine`'s frame log is the same, and what
  flips is ecx and edx for the two `PedsKilledOfThisType` loads of one sum.

**Learned**
- The frame's reference counts are taken before cross-jumping. A statement in both arms of a test counts twice though
  one copy survives, so "one reference more than the code has" means a merged copy: look for instructions of an arm
  sitting ahead of the jump (hoisted) or a jump into the other arm's tail.
- A slot swap with the loads unchanged is an operand order: the list follows the last references, so the frame only
  repeats what the commute sort decided.
- A 12-byte vector can't sit below a 4-byte local in an unsorted frame. Where the original has one there, it's three
  floats.
- A pad's bad count can be read off one compile pair: the `constant` line whose bucket changes.

**Decided**
- The fHitGround and both-arms forms are tagged, though the frame says the original had them: they differ from
  Android's text and nothing but the frame shows them.
- The pad wasn't touched. With today's source it guards one function against one count in 64, and it leaves less
  room (16 declarations) than no pad would (54): for the maintainer to drop or re-centre.

**Next**
- 4c9680: what picks the scratch register of a memory-to-memory copy.
- The drafts left above, starting with those whose frame size differs (a slot that is or isn't shared).
