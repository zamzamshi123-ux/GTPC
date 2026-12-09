# 2026-11-13: carctrl.cpp's TestCollisionBetween2MovingRects (ch7)

**Done** (#27): `CCarCtrl::TestCollisionBetween2MovingRects` (425b30, 1,088 bytes) matches and is accepted
(FAKEMATCH #2149 for where `ReturnVal` is set, which the draft already had).

- The draft had Android's two stores (`MinValN = 1.0f; MaxValN = 1.0f;`) in all eight "too late" and "moving away"
  arms, in forms tuned arm by arm. The original has no store of the maximum in the four "too late" arms. With only
  `MinValN = 1.0f;` there and Android's two statements in the other four, it matched.
- `CCarCtrl::PickNextNodeToChaseCar` (426ef0) is one structural hunk closer: its lane test is `if (LanesToChooseFrom <
  0) NewLane = OldLane; else { ... }`, the short arm first, which Android's text has no statement for. The registers
  and slots above it are as they were, and no count of unused locals from 0 to 19 matches with this form either.
- `CCarCtrl::PickNextNodeRandomly` (42de80) wasn't changed: it has no such load of `OldLane`, and I ran out of room
  before reading the rest of it.

**Learned** (docs/symptoms/2026-11-13-0622-*): cl never drops a redundant store of a constant, so a store Android has
in every arm and the original in some is a statement to remove, not a form to find.

**Decided:** the missing stores aren't tagged: the binary has no instruction for them. `ReturnVal`'s placement is.

**Next:** `PickNextNodeToChaseCar` and `PickNextNodeRandomly` still differ in registers and stack slots that follow the
function's count of locals (#2104, #2112).
