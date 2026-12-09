# LimitToMap, GetClockTime, LoadCarGenerator, GenerateAmbientPeds and PlaceMarker (gc5)

**Done:**

- `CRadar::LimitToMap` (583350, #184): with `limit_amount` set by an if/else instead of the ternary, the second clamp
  computes the scale first, as the original does (FAKEMATCH #1730). Every operand order and parenthesisation of the clamp
  itself left the same 5 bytes.
- `CLoadingScreen::GetClockTime` (590280, #187), `CFileLoader::LoadCarGenerator` (537990, #153) and
  `CEntryExit::GenerateAmbientPeds` (43e8b0, #28), three of the four drafts of the 1230 symptom (an integer instruction
  on the other side of an `fmul` by a constant): parentheses moved it. Round GetClockTime's quotient they read as style;
  round LoadCarGenerator's `m_r` and GenerateAmbientPeds' `spawn` and heading they're FAKEMATCH #1735.
- `CCheckpoints::PlaceMarker` (722c40, #311), still a draft: the stores under a test of `pCP`, with the last fallback's
  store under a positive one, give the original's shared epilogue (173 bytes off to 2). What's left is the order of
  the x term's two `FindPlayerCoors` results, which 25 forms didn't move.

**Learned:** three symptom files (1636, 1637, 1638).

**Next:** the fourth 1230 draft, `CVehicle::AddReplacementUpgrade` (6d3830), is in gb2's area: parentheses round its
member are worth a try there.
