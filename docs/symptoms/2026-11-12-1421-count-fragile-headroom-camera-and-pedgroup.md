# Count-fragile windows: Camera.cpp's two are wide or centred, PedGroup's is one bucket

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** measured with 0-64 `void zzPad<k>();` lines at line 1 of the unit (cntfrag's nsweep.py, symptoms
2026-11-12-1240 and 1349). The three functions have three different kinds of window:
- `CCam::Process_DW_CamManCam` (51b120) follows `extern CHandShaker gHandShaker[6];`. Its window is 43 contiguous buckets
  of 64. After #1980 it was at the top edge, with 1 symbol up and 41 down.
- `CCam::ProcessArrestCamOne` (518500) follows its own string literal `"BUSTED"` (`TheText.Get("BUSTED")`, found with
  nbody.py). Unused locals placed before that statement break it, and locals placed after it don't. Its window is 8
  contiguous buckets (-4..+3) plus two lone ones (+5, +9). It already sits in the middle of them, with 3 up and 4 down,
  and a literal can't be moved.
- `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTasks` (5f8180, #1602) follows `CTaskComplexSequence();` in
  TaskBasic.h. Its window is a single bucket. Sweeping at line 1, or just ahead of the constructor in TaskBasic.h, gives one
  matching count of 64 either way. Inserting 0-16 declarations after PedGroup.cpp's includes or just before the function
  changes nothing. So no placement gives it any room. Android's include order without the pad misses by 22 (it would
  need 22 more symbols).

**Try:** only 51b120 can be moved. Moving `CHandShaker` and its `extern` from just before `gPlayerPedVisible` to just ahead
of `class CIdleCam` gives 25 up and 17 down. That is Android's Camera.cpp order, where `gHandShaker` (line 118) comes
before `CIdleCam` (line 249). Two other placements were measured: ahead of `inline CEntity::GetBoundRadius` gives
28 up and 14 down, and right after the includes gives 27 up and 15 down. All the matching-build Camera.cpp functions
compare as before. CIdleCam's class moves the count by about 24, not by its 60-odd members: its 39 data members don't
count. Because the block stays ahead of 518500, moving it doesn't change 518500's count. Any header change still moves
both, so the unit as a whole now takes +3/-4 header symbols, limited by 518500.

In the `/DNONMATCHING` compile, 51b120 differs with this placement, though it matched with the old one. The draft-only
declarations add 26-46 symbols ahead of `gHandShaker`. Only the matching build has to match. But when those declarations
are un-gated, they use up the 25 symbols of room.

PedGroup's 50-declaration pad stays. A single-bucket window has no middle to aim for, so any natural form that landed on
it would break on the next header change just as the pad does.
