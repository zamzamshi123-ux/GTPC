# 2026-11-12: pa1, the inline IsSphereVisible and ProcessArrestCamOne's text.h (taken over by pa2, 2026-11-13)

**Done.** na14's header change (docs/symptoms/2026-11-12-1651) on fresh main: the three-argument
`CCamera::IsSphereVisible` is a Camera.h inline, Android's FRUSTUM enum is in CCamera, Camera.h includes Draw.h, Game.cpp's
own CDraw is gone, and the 420bc0, 420bd0 and 420c40 rows are carctrl.cpp's.

- `CStuckCarCheck::Process` (465680) matches and is accepted.
- `CPathFind::GeneratePedCreationCoors` (44e790) is 2 bytes off (800 on main), still a draft.
- pa1 (#2063) kept `CCam::ProcessArrestCamOne` (518500) by including text.h after PostEffects.h (FAKEMATCH #2062).
  On main after #2088 and #2098 that place broke both 518500 and `Process_DW_CamManCam` (51b120).
- pa2: text.h is right after messages.h, Android's neighbour, and #2062's tag is gone. There 518500 has room for 30 more
  symbols ahead of the include block and 7 fewer. The CHandShaker block (with #2088's GetBoundRadius after it) moves up
  to just ahead of `CCamera::ProcessFOVLerp(float)`, which puts `gHandShaker` at bucket 42, with room for 21 more and
  21 fewer for 51b120. Measured in docs/symptoms/2026-11-13-0054.
- Against main's build, only two functions differ: `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (#1602,
  re-tuned locally to 38 PedGroupPads from 40) and `CTrain::AddNearbyPedAsRandomPassenger` (6f8170, one declaration at
  train.cpp's #1204 pad spot fixes it). Stats (#1259) no longer flips. Neither re-tune is committed.

**Decided.** Declarations and include order only in Camera.cpp. No function body there changed (#26).

**Next.** 44e790's two spill slots. 6f8170 is count-fragile at a single bucket. It has no pad of its own, so the
#1204 comment should name it too once the pad is re-tuned.
