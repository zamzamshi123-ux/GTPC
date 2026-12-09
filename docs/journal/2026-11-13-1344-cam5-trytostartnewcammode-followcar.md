# 2026-11-13: cam5: TryToStartNewCamMode matches, Process_FollowCar_SA at 4 bytes

**Done.** Three of Camera.cpp's four drafts that are in config/rewritten.csv (#26):

- `CCamera::TryToStartNewCamMode` (51e560) matches and is accepted: 4977 bytes off by the count, nine hunks by the
  sequence diff, all of them which copy of the cases' shared tails cross-jumping keeps.
- `CCam::Process_FollowCar_SA` (5245b0), still a draft: 3087 bytes off to 4 (one `fld`/`fmul` pair).
- `CCam::Process_FollowPed_SA` (522d40), still a draft, unchanged at 1255 bytes (28 hunks), with what the block log
  says about it in its comment.

`CCamera::CamControl` (527fa0) wasn't worked on.

**Learned.**

- All four are `patched` in rewritten.csv, not `moved`: SecuROM replaced one or two six-byte instructions in each
  (`sub esp, 290h` and its `add` in TryToStartNewCamMode), and the asm has those back as cl's own bytes. So cl 13 can
  give every byte, and TryToStartNewCamMode is a plain match (`--accept`), not a dual one. `dual.py` on the drafts
  says VC10's build is far from Steam's for these (198 hunks for TryToStartNewCamMode, whose Steam function is 133
  instructions shorter than VC10's of our source; 250 for FollowCar_SA), which wasn't looked into further: with cl 13
  able to match, it isn't needed.
- TryToStartNewCamMode: MOVIECAM16, 18 and 19's distance test as two `if`s (docs/symptoms/2026-11-13-1344-a-return-
  false-joined-by-or-*), and the heli cameras' angles as `DEGTORAD(60.0f)`, `(190.0f)`, `(145.0f)` and `(28.0f)`
  (docs/symptoms/2026-11-13-1344-a-float-one-bit-off-*).
- FollowCar_SA: the beta swing's clamp is `MIN`, the macro (docs/symptoms/2026-11-13-1344-a-product-kept-on-the-x87-
  stack-*). What's left is the x term of the FOV's first speed dot product, which follows the numbers C2 gives
  DotProduct's two reference temporaries ($1499 and $1540; the original's had the speed's the higher mod 8 and the
  lower overall). About a hundred forms tried, listed in its comment.
- FollowPed_SA: the fade arms' copies of the join are the layout pass's `copy`, which ours misses by one (cost 21
  against a limit of 20), and that goes back to the constant 0's register
  (docs/symptoms/2026-11-13-1344-the-layout-pass-copies-a-join-*). Not solved.

**Decided.** The two `if`s are tagged FAKEMATCH (#2246): Android has one test joined by `||`, the code is the same
either way, and only the merge order says which the original had. `DEGTORAD` and `MIN` aren't tagged: the first is
the data's own bytes (Android's decimals are off by one bit, for the maintainer to report on the Android project),
the second is a form Android's source uses throughout and the only one that gives the original's x87 code.

**Pins.** `il-dump.py --grep 'gHCM|gHandShaker|TheText|BUSTED'` before and after the accept: TheText 31, gHandShaker
47, gHCM 13 and the BUSTED string 26 both times. TryToStartNewCamMode, its `#include`s and its constants come after
ProcessArrestCamOne in the file, so nothing ahead of it moved.

**Next.** FollowCar_SA's x term wants one of the two temporaries' numbers moved (its comment has the windows).
FollowPed_SA wants the zero's live range to start at the join. CamControl is untouched.
