# CDecisionMakerTypes's constructor and GetDecisionMakerTypes (#57, #55)

**Done:** script.cpp now declares `CDecision`, `CDecisionMaker` and `CDecisionMakerTypes` from Android's
PedIntelligence.h, offsets checked against the constructor, and defines `CDecisionMakerTypes::GetDecisionMakerTypes`
(`4684f0`), which PC has out of line. That emits the rest as script.cpp's copies:

- `4684f0` `GetDecisionMakerTypes` matches, eh funclet included.
- `4634c0`, labelled `CDecisionMakerTypes`'s destructor, is `CDecisionMaker`'s: an empty function the constructor hands
  to the vector constructor with `CDecisionMaker`'s constructor. It matches, so PC's `CDecisionMaker` has an empty
  destructor, which Android's doesn't declare.
- `4650a0`, labelled `CDecisionMakerTypes`'s constructor, is `CDecisionMaker`'s, and `4650f0` (`??0CDecisionMakerMgr`)
  is `CDecisionMakerTypes`'s. The crack moved both, and they're equivalent: only its padding differs.

**Learned:** the constructor's loop over the three static arrays only comes out right with `m_bIsActive` set first
(symptoms/2026-11-10-0216-array-fill-loop-order.md). PedIntelligence.cpp's and Init_overlay.cpp's own `CDecisionMaker`
still have no destructor; nothing they match needs one.
