# CCam's smaller camera modes (#26)

**Done.** Took eleven of CCam's functions from #26, the smallest named ones, as SalihOPP still works on CCamera's. Seven
match: `Init`, `Using3rdPersonMouseCam`, `Process_Fixed`, `Process_SpecialFixedForSyphon`, `GetLookFromLampPostPos`,
`RotCamIfInFrontCar`, and `bIsLampPost` brought along, as `GetLookFromLampPostPos` only matches with its body above it.
Three are drafts: `Process_AttachedCam` (12 bytes: a spill's place and two `+=` operand orders),
`Process_Cam_TwoPlayer_Separate_Cars_TopDown` (2 bytes: one fadd's operands) and `Process_DW_PlaneCam3` (frame slots and
registers). CCam's constructor and destructor (517730, 5097d0) are left in asm: they're the out-of-line copies of the
header's `CCam() { Init(); }` and `~CCam() {}` that `CCamera::CCamera`'s vector constructor points at, and only come out
once CCamera's constructor and destructor are compiled.

**Learned.** CCam on PC isn't Android's from the start: there's no `ResetKeyboardStatics`, two more ints before
`DirectionWasLooking` (0x28) and eight more floats before `m_fTimeElapsedFloat` (0x90). From `m_fTilt` (0x94) to the end
(0x238) it is Android's. The unplaced floats are `field_XX` until a function shows which they are. A same-file callee
that writes nothing lets `cl` keep a pointer across its call (see symptoms).

**Next.** GetVectorsReadyForRW (sub_509ce0) is Android's, called where Android calls it, and short; WellBufferMe
(sub_509ae0), GetCoreDataForDWCineyCamMode (sub_517130), IsTimeToExitThisDWCineyCamMode (sub_517400) and
Finalise_DW_CineyCams (sub_50dd70) are placed by their callers here. The DW cameras share PlaneCam3's shape, so its frame
may come out of looking at them together.
