# 2026-11-12: Render2dStuff closer, SetupVehicleUpgradeFlags left (na1)

**Done:** the draft `Render2dStuff` (53e230, Main.cpp, #161) goes from 532 bytes off to 27. Two changes:

- The screen scales are written `180.0f * (RsGlobal.screenHeight / 448.0f)`, the constant first and the scale in
  brackets, as docs/symptoms/2026-11-07-1007 found for Frontend.cpp. The draft had `screenHeight * fScale * 180.0f`
  with volatile scales to keep cl from folding the two constants, which that form never needed.
- Each of the four border rects is a `CRect(...)` temporary passed straight to `CSprite2d::DrawRect`, the sniper's and
  the camera's pairs each in their own branch. One rect assigned field by field was 62 bytes off after the first change;
  the temporaries give the original's slots, its stores of all four fields every time and its branch join
  (docs/symptoms/2026-11-12-1418).

What's left is one `fiadd` in each of the three `screen / 2 + distance * scale` sums, which the original does before
pushing DrawRect's arguments and cl after the first push. The sums the other way round, a cast of the half to float, and
`* (1.0f / 448.0f)` for the scale gave the same bytes.

`CAtomicModelInfo::SetupVehicleUpgradeFlags` (4c4570, #89) is unchanged: both the compact exe and Steam's 4ce530 test
each prefix table's first entry against NULL before its loop, with the string's address already in a register, and
every form tried (listed on #89) lets cl 13 and VC10 fold that test.

**Next:** other drafts in na1's list. Most have notes from three or more passes; the ones that moved here did so from a
symptom file the draft's notes hadn't tried.
