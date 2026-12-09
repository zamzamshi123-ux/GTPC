# 2026-11-14: CVector's members as the original declares them; form A still resists in three functions (solo53)

**Done**
- Read the original's CVector from libGTASA.so's DWARF (the class DIE's members and lines, and the lines of the inlined
  copies' parameters for what's defined after the class). Ours lacked `operator*=(const CVector &)`, FromDivide,
  FromUnitCross and Eq, had the two matrix products in another place, and defined the compound operators in the class
  where the original defines them after it (129-165).
- Vector.h now has the original's members in its order, the four new ones declared only (no copy of them exists, and
  Android declares them so), and `+=`, `-=`, `*=(float)`, `*=(const CVector &)` and `/=` defined after the class.
  Magnitude and MagnitudeSqr stay as main has them. This flips only the three pads:
  `CCam::Process_DW_CamManCam` (51b120, #1980, 113 bytes), `CStats::ConstructStatLine` (55a780, 3 bytes) and
  `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (5f8180, 9 bytes).
- Re-measured form A on top of it with solo49's five natural edits: 6 failed (the 3 pads and 66fda0, 6b1880, 6b9250)
  against solo49's 7. 52fe10 and 6240b0 match. Details in docs/symptoms/2026-11-14-1226-*.

**Learned**
- The two count-fragile functions under A wanted the original's declarations: the members alone, in order, with the
  operators defined after the class, are what moves them back. Declaring `*=(const CVector &)` without the out-of-class
  body leaves CAEPoliceScannerAudioEntity::PlayLoadedDialogue (4e6f60) off, and Android's `operator*(CVector, CVector)` in
  Vector.h flips four more, so Physical.cpp's and Floater.cpp's copies stay.
- 6b1880 and 6b9250 both want two nodes fewer than our text under A, and in both the window holds the static-frames
  test, whose two MagnitudeSqr() are the two nodes A adds there.

**Decided:** not switching to form A: three matched functions still have no natural form under it. The members and the
operator layout are the original's and flip nothing but pads, so they go in on their own ([pads flip]); form A, and
solo49's edits with it, wait for the static-frames test's form and 66fda0.

**Next:** the static-frames test in CAutomobile::ProcessControl and CBike::ProcessControl (the DWARF's columns put
3 more characters before the first line's multiply), then 66fda0's call order, then form A with solo49's edits.
