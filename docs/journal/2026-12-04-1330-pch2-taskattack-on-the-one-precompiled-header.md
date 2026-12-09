# 2026-12-04: TaskAttack on the one precompiled header (#4885, pch2)

**Done:** TaskAttack.cpp compiles with precompiled.h, and precompiled_taskattack.h (precompiled.h's headers, then
ColModel.h, Placeable.h and `<vector>`), its creator and its project entries go. Two include lines at the head of the
unit stand in for it, tagged FAKEMATCH #4957 under the user's 2026-12-04 ruling ("anything tagged"):

- WeaponInfo.h ahead of PedGroup.h. The original's run starts with the precompiled `CVector::Magnitude2DSqr` (61c0f0),
  then WeaponInfo.h's copies (61c110-61c180), then ColModel.h's `CBoundingBox::SetBoundOffset` (61c1a0), then
  TaskAttack.h's. With Android's include order PedGroup.h → Entity.h brings ColModel.h in first, so SetBoundOffset's
  copy comes ahead of WeaponInfo.h's. WeaponInfo.h isn't one of the unit's include lines (it comes through PedGroup.h's
  chain), which is why pch1's include-line search didn't find this.
- AEUserRadioTrackManager.h first, for its IL only: read first, WeaponInfo.h's records are then below Magnitude2DSqr's
  `.pch` offset and its copies come ahead of it. Of the 81 headers that don't reach ColModel.h, Entity.h, Camera.h or
  handlingMgr.h, measured in that slot, only AEUserRadioTrackManager.h (the largest, 81 KB of IL) gives 0 out of order;
  the rest leave Magnitude2DSqr out (or worse).

**Learned:** a copy that has to come *later* than its header's place in the unit can come from reading a header the
unit reaches only indirectly earlier, so that the others' copies go ahead of it. pch1's search moved only the unit's
own include lines.

**Gates** (on origin/main 0c2e7ac5d): in the PR.
