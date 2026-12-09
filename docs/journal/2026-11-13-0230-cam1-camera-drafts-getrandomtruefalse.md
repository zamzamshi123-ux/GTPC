# cam1: Camera.cpp's drafts re-measured; PlaneSpotterCam and HeliChaseCam match through GetRandomTrueFalse's body

**Done.** All 17 Camera.cpp drafts (#26) re-measured on main after #2019 (no change from before it):
50eb70 778, 50f3f0 824, 50f970 2139, 5105c0 3673, 511b50 724, 512b10 4, 519810 2425, 51a740 2, 51b850 1908, 51c250 461,
51c760 68, 51cc30 18, 51e560 4977, 521500 2381, 522d40 1255, 5245b0 3087, 527fa0 12177 bytes.

- `Process_DW_PlaneSpotterCam` (51c250) and `Process_DW_HeliChaseCam` (51a740) match. Both stored a random bool where
  the original goes through al; General.h's `CGeneral::GetRandomTrueFalse` as an if and else gives that
  (docs/symptoms/2026-11-13-0230-getrandomtruefalse-*). HeliChaseCam then takes Android's branch order (the invalid case
  first, then the two random bools), keeps the bracket round src.x's lerp, and needs gHCM's `extern` ahead of
  `AvoidTheGeometry`'s statics for its symbol number (docs/symptoms/2026-11-13-0230-process-dw-helichasecam-*).
- The body change makes `CCarCtrl::ChoosePoliceCarModel` and `InteriorGroup_c::SetupHousePeds` test the bool again, so
  their ternaries are if/else now. Those, the bracket and gHCM's place are FAKEMATCH #2103.
- The PedGroup.cpp pad (#1602) flips: with 36 declarations instead of 38 it matches (of 30-41 only 36 did). Left at 38 for
  the maintainer. Stats.cpp's pad flipped with the if/return body and doesn't with the if/else one.
- Camera.cpp's asm-only copies (420d90, 5097e0, 5097f0, 509820, 50e400, nullsub_292-307, and 420be0-420c30, which
  functions.csv puts under Placeable.cpp) have no references in the exe, not even from data. The 16 nullsubs are
  `ret 10h` stubs, the shape of an empty `Process_*(const CVector &, float, float, float)`, but Android has only one empty
  one (`Process_BehindCar`) and nothing says which stub it would be, so they all stay in asm. `Process_Cam_TwoPlayer`
  (525e50) has no draft.

**Learned.** A Camera.cpp draft compared with `/DNONMATCHING` counts every draft's symbols ahead of it, which the matching
build doesn't, so a draft can match there and fail on accept. Accepting a function with guarded statics renumbers the
`$S` guards of the ones after it, and each renamed guard takes an alias row.

**Not moved.** `Process_AttachedCam` (4 bytes, Source.x/pos.x loaded the other way round only in x; const references for
both positions changed nothing). `Process_DW_PlaneCam2` (18): its pushes now match and only the copy of `dst + fwd * k`
into src is scheduled differently; without the brackets round its two scale factors it's 71. `Process_DW_PlaneCam1` (68)
as na13 left it.

**Next.** #2103's single body for both shapes; the PedGroup pad.
