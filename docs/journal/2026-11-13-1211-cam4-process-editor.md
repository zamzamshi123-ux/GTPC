# 2026-11-13: cam4: Process_Editor matches, and moves ProcessArrestCamOne's string

**Done.** `CCam::Process_Editor` (50f3f0, 824 bytes off) matches and is accepted (#26), in a pull request of its own:
it sits ahead of `CCam::ProcessArrestCamOne` (518500) in the file, so its accept moves the "BUSTED" string's number
from 17 to 6 mod 64, where that function swaps its two loads again (9 bytes at 518b2a). The pads aren't touched.

**Learned.**
- The position copied in each arm of GetPosition's test came from the *other* branch: `TargetCoors = Source;` written
  member by member gives that branch the same two last stores as the position copy, cl sinks them into the join and
  then duplicates the small copy (docs/symptoms/2026-11-13-1211-*). Android's zero vector added there is `+ 0.0f` on
  each member, which cl drops.
- cl folds `x * c1 / c2` into one multiply; the original's two are a bracket between them, and DEGTORAD is one for
  Alpha's degree.

**Decided.** The member copy isn't tagged: the asm's three direct loads are what a member copy gives and what a vector
copy doesn't, and the zeros are Android's. Beta's `(XValues * 0.02617994f) / 19.0f` is tagged (#1766), as no macro form
gives 1.5 degrees as one constant inside a bracket. The draft's two named products (AlphaChange, BetaChange) are gone.

**Pins.** With Process_Editor accepted: TheText 29, gHandShaker 45, gHCM 11 as before; the string 17 to 6 (its number
+53: the function's statics, literals and locals). Eleven more `ArrestPadN` declarations (27) put it back at 17, and
with them, locally and not committed, the build matched and the other three gates passed. One more (17 pads, the string
at 7) is inside the window too, at its edge.

**Android.** Its `TargetCoors = Source; TargetCoors += CVector(0.0f, 0.0f, 0.0f);` may be three member assignments with
`+ 0.0f` in the source: worth trying there.

**Next.** Process_M16_1stPerson (5105c0), also ahead of ProcessArrestCamOne.
