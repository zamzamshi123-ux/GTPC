# Camera.cpp: CCam's look functions and Process

#26, branch `chunk-26-camera-p8c-zsrv`.

**Done:** `CCam::LookBehind` (`520690`), `CCam::LookRight` (`520e40`), `CCam::LookLeft` (`527f90`) and `CCam::Process`
(`526fc0`) match. The two PC-only helpers that `Process` calls on the active camera are Android's `LookBehind` and
`LookRight(bool)`: `Process` calls them exactly where Android's does (`LOOKING_BEHIND`, then `LookRight(false)` and
`LookRight(true)`), their bodies follow Android's tests and branches, and `527f90` is `return LookRight(false);`, Android's
`LookLeft`. `CCam::Process_FollowCar_SA` (`5245b0`) is a draft.

**Learned:**
- PC's `LookBehind`/`LookRight` read their mode test as `MODE_CAM_ON_A_STRING || MODE_BEHINDBOAT || MODE_BEHINDCAR`, use
  `MAX(0.6f, ...)` for the look-back distance, and set the left/right sign before its `if` (`1.0f`, then `-1.0f` for left).
- `CCam::Process` needs a separate `MODE_SNIPER` case (see the symptom file of the same time): cl merges its body with the
  M16 one, but its loads still turn the register rotation for every case after it.
- `vecPedPosEst`/`vecPedPosTrend` are `static CVector`s with dynamic initialisers: defined above any function with
  guarded statics they renumber the guards, so they and `CCam::Process` sit at the end of the file. The `--nonmatching`
  build's guard numbers for four drafts still moved by two, and got alias rows of their own.
- The new `CCam` declarations moved three count-sensitive functions: `CEventHandler::ComputePotentialPedCollideResponse`
  (`4c27d4`, fixed by declaring Android's `AvoidWallsTopDownPed` after `LookRight`, with a comment), `CStats::ConstructStatLine`
  (Stats.cpp's pad now 3) and `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (PedGroup.cpp's pad now 22), as of the merge with main at d190285a1.

**Next:** `Process_FollowCar_SA` is close (see its comment): its first speed dot product has the x term's operands the other
way round, and the original keeps `fDiffMult` on the FPU and spills the "alternative speed" magnitude where ours computes
the product late. `Process_Cam_TwoPlayer` (`525e50`) is matched on SalihOPP's `chunk-26-camera-big` and was left to it.
