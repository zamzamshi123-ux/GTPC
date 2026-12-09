# 2026-11-11: CCamera::Process, TryToStartNewCamMode and CamControl as drafts (#26)

**Done:** the three biggest CCamera functions are drafts in Camera.cpp, each under `#ifdef NONMATCHING`:

- `Process` (52b730): 9 bytes off. The frame, slots and every instruction match except where the scheduler puts one
  load in the first interpolation branch. PC-only parts: fades run only while `m_bFading`, the LOD and generation
  distances aren't scaled further, the shake force is scaled in place, there's a static (8ccf20, 1.3), and a flag
  (b70143) is cleared when not interpolating.
- `TryToStartNewCamMode` (51e560): 0x1c3c bytes against 0x1c30. Each case is right. cl cross-jumps the cases' shared
  tails into MOVIECAM16's copy, where the original keeps MOVIECAM1's (for the fixed cameras) and MOVIECAM20's (for
  TakeControl and the water check). Ours also merges MOVIECAM15's and 16's identical `CamDiff.Magnitude() < 3` tests,
  which the original doesn't.
- `CamControl` (527fa0): 0x376c against 0x3790, frame 0xb4 as the original. PC's car and ped zoom cycle on the pad's
  camera-mode buttons, with no touch or HID code. It also has a first-person-on-foot mode (flags at 0x1f/0x20) and its
  own aim-weapon cut rules. Most of what's left is three constants the original keeps in registers through the idle
  block.

**Learned:** see the three symptom files from 1524 to 1526. Adding members to Camera.h flips Stats.cpp's and
PedGroup.cpp's pad-tuned functions, so members that only drafts use go under `#ifdef NONMATCHING`, with the pad kept in
`#else`. A separate local for one branch's copy of a split variable brought Process's two swapped slots back. Writing
the source again after a copy keeps the copy in memory. The parentheses search (#1706's greedy.py) found nothing for
Process.

**Next:** TryToStartNewCamMode's cross-jumping. Find what makes the original keep MOVIECAM1's and MOVIECAM20's tails,
for example the cases' local scopes or how the conditions are written. CamControl: the constants held in
ebp/ebx/edi.
