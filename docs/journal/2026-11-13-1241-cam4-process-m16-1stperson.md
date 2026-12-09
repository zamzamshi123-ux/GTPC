# 2026-11-13: cam4: Process_M16_1stPerson's draft 3673 bytes off to 147

**Done.** `CCam::Process_M16_1stPerson` (5105c0) is the original's length with its frame, 147 bytes off in three
places (#26). Still a draft. Process_AimWeapon (#2218, merged) and Process_Editor (#2222) went ahead of it.

**How.** The byte count said nothing while the lengths differed (the draft was 0x28 longer, so every later line
counted). A sequence diff of the two instruction streams with targets and addresses normalised
(scratch `sd.py`: 174 of ours against 185 of the original's at the start) gave the real hunks, and each was a
statement:
- Android's order in the zoom arms, and Process_Rocket's two-statement input form (174 to 132);
- `case 0:;` ahead of `default:` (142 to 46; docs/symptoms/2026-11-13-1241-a-jump-table-*);
- the bike branch's assignments, read off the store order and where the stores sit against the call;
- the rate assigned again before the down limit, the heading's step kept in the rate's variable, and its if/else
  (107 to 15; docs/symptoms/2026-11-13-1241-two-values-in-one-slot-*);
- Rocket's written-out products in the pad arm for the draft's five named ones (the length).

**Left.** The two blends and the bump's product chain, all ordered by C2's numbers: fRate and fAngTime have to be
numbered past the first pool of 31 with StickBetaOffset in its last four, and m_fCamBumpedHorz's pointer temporary 0
mod 4. That's four or more referenced locals ahead of StickBetaOffset that neither Android's source nor this has.
Tried: Android's initialisers at the top and at fStickX (no change: a zero that's assigned over isn't a reference
here), unused declarations (none), initialised dummies (they change the frame), named sensitivities in either arm.
The function's comment has the numbers.

**Decided.** The forms that differ from Android's (the step in fSoftMoveRate, the second assignment of the rate, the
if/else, the chained assignments reversed, `case 0:;`) stay untagged while it's a draft; each has its evidence in the
comment. If it matches, `case 0:;` is the one to look at again.

**Android.** Worth trying there: the step assigned to fSoftMoveRate, and the reversed chains in the bike branch.

**Pins.** A draft: nothing in the matching build changes.

**Next.** Process_FollowPed_SA (522d40) and the other large drafts, with the sequence diff first.
