# 2026-11-12: two bracket FAKEMATCHes moved into getters' own returns (fm1)

**Done**
- `CRopes::FindPickUpHeight` (556760, #1878): Android's `CModelInfo::GetColModel(index)` text, with its return in
  brackets. The brackets are the inline's own return, which both its callers (`CRope::PickUpObject`, 5569c0, and the
  `CRope::Update` draft) get when it's substituted, as Timer.h's getters' do (docs/symptoms 2026-11-11-1435): that rule
  makes them the natural form, not a FAKEMATCH. 556760 and 5569c0 match.
- `CAESound::GetRelativePlaybackFrequencyWithDoppler` (4ef400, #1873's last spot): Android's getters
  (`GetDistanceFromCameraLastFrame`, `GetDoppler`, and `GetDistanceFromCamera` for the member Android reads directly)
  with their returns bracketed in AESoundManager.h, in place of brackets round the three members at the call. Nothing
  else uses the three getters. Android's member for the second argument is 28 bytes off, and Android's product order
  50-60.

**Learned**
- A redundant bracket at a call (or round a lone member) that matches can often move into the inline the value comes
  from, when the source has one: `return (x);` there is substituted with its brackets, so every caller gets them.
  Search for an Android getter of the bracketed member or expression before keeping the call-site brackets.

**Next:** none of the other bracket tags in game code has an Android getter or macro for its bracketed operand
(#2055's mass, #1622's width product, #1188's burst product).
