# 2026-11-13: cam5: Process_Cam_TwoPlayer matches

**Done.** `CCam::Process_Cam_TwoPlayer` (525e50, 2416 bytes), which had no draft, is written from Android's source,
matches and is accepted (#26). `PEDCAM_SET`'s two limits are `DEGTORAD(45.0f)` and `DEGTORAD(85.0f)`.
`CCam::Process_M16_1stPerson` (5105c0) is unchanged at 147 bytes, with one measurement added to its comment.
`CCam::Process_DW_BirdyCam` (51b850) and `CCamera::CamControl` (527fa0) weren't worked on.

**Learned.**

- Process_Cam_TwoPlayer's first build from Android's text plus PC's own code (the two pads' camera buttons cycling
  `n2PlayerPedInFocus`, the one-argument `AimWeaponLeftRight`, zeros for the single-player modes' angles) was 11 hunks
  off by the sequence diff. Four things, each in the asm: the loop is `while (TestCount < 21)` and the help counter
  `< 6`; the swing's clamp is `MIN(1.0f, x)`; and case 1 hands the target back to player 0 in each arm of its
  if/else, not once after it (the three hand-backs load `Players[0].pPed` into ecx, edx and eax in turn, where one
  statement after the if/else gives two of them the same register:
  docs/symptoms/2026-11-13-0350-identical-case-bodies-* and 2026-11-07-1212-a-store-both-arms-share-kept-twice).
- Its data check then failed on `PEDCAM_SET` (`data at 8cc548 differs`, with the first sixteen bytes the same): the
  down limit is 0x3fbde44f, `DEGTORAD(85.0f)`, where Android's `1.4835298f` is 0x3fbde44e. Process_FollowPed_SA's
  draft had the same line in its output. Same finding as TryToStartNewCamMode's angles
  (docs/symptoms/2026-11-13-1344-a-float-one-bit-off-*).
- Process_M16_1stPerson: a probe with initialised dummy locals separates its three differences
  (docs/symptoms/2026-11-13-1359-a-count-probe-*): the beta blend is the count, four more referenced symbols ahead of
  it; the alpha blend's spill and the bump's first product aren't. The two chained assignments written as four
  statements give the same code.

**Decided.** Nothing in Process_Cam_TwoPlayer is tagged: where it differs from Android's text the asm shows the form
(two returns with their own loads, the compare's constant, which arm falls through). The differences are listed in
its comment for the Android project.

**Pins.** `il-dump.py --grep 'gHCM|gHandShaker|TheText|BUSTED'` before and after: TheText 31, gHandShaker 47, gHCM 13,
the BUSTED string 26. The function, its constants and its "WRN2_2P" literal are at the end of the file.

**Next.** M16's count (which four symbols), FollowCar_SA's x term and FollowPed_SA's zero register are all C2
numbering or allocation with the source's statements right; BirdyCam's frame and CamControl are untouched.
