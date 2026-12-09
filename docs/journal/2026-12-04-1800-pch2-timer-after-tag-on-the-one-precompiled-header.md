# 2026-12-04: Timer.h after tag.h in the one precompiled header, and Game.cpp's exception (#4885, pch2)

**Done:** in precompiled.h, Timer.h now comes after tag.h (the user approved this on 2026-12-04). That's the order
precompiled_tlate.h had, so its four units (AERadioTrackManager, AEStaticChannel_PC, cheat, record) and script5 (empty
header) compile with precompiled.h. The file is renamed to precompiled_game.h (creator: ide/pch/precompiled_game.cpp) and
now holds the old order, Timer.h first, for Game.cpp alone. That's the one exception the user ruled on for the cycle
below.

**The cycle:** two precompiled copies always come out in the order of their `.pch` offsets, so three units' original
copy orders constrain precompiled.h by themselves:
- Camera has CDraw's copies (509700-509730) ahead of CMaths::Tan/ASin (509740), so Draw.h comes before Maths.h;
- record has CMatrix::Scale (459350) ahead of CTimer::GetPPPPreviousTimeInMilliseconds (459380), and carai and cheat
  agree, so matrix.h (and through it Maths.h) comes before Timer.h;
- Game has CTimer::GetCurrentTimeInMilleseconds (53bad0) ahead of CDraw::SetLODDistance (53baf0), so Timer.h comes
  before Draw.h.

No order satisfies all three. With Timer.h after tag.h, Game.cpp is the only unit left out.

**What the move costs** (a full build with no pads, then a map comparison): 13 objects change layout. Twelve are fixed
in the unit, tagged FAKEMATCH #4979:
- Clock, credits, mblur, Frontend_PC, lights, TaskFlee, TaskPartner, taskallocator, TaskCollisionResponse and TaskCar
  each read one header first for its IL: the smallest of pch1's hsize list that gives 0 out of order in a one-unit
  compile. For the task units that's AEUserRadioTrackManager.h, because smaller pads include TaskTimer.h themselves.
- script8 reads three headers first (Pad.h, fxEmitter.h, ModelIds.h). Its blocker is the own CTaskTimer::IsOutOfTime
  (needed above GetTimeInMilliseconds' `.pch` 0x8e22), and no single header that doesn't include TaskTimer.h lands it.
- Placeable defines the two IsWithinArea overloads and InitMatrixArray after FreeStaticMatrix. They're held either way,
  and taking their IL out from ahead of ShutdownMatrixArray and FreeStaticMatrix puts those two ahead of the precompiled
  `CMatrix(float)` again (Timer.h's bodies no longer push matrix.h's later in the `.pch`).

**Gates:** in the PR.

**After #4960, #4962 and #4968 merged** (main merged in): with Timer.h's bodies gone from the head of the `.pch`, every
offset after them is about 0x800 lower, and two of those units' windows move.
- Collision.cpp: `CColLine()`'s record (0x3ce7) is now past `operator/(const CVector &, float)` (0x39ca), so ColLine.h
  is read ahead of `<new>` and ColBox.h (0x36b3, in the 0x2bda-0x39ca window). Tagged under #4958.
- AnimBlendAssocGroup.cpp: the window for CAnimBlendStaticAssociation's records is now 0x703e-0x752f, so World.h takes
  autopilot.h's place among its three pads (0x72e3). Tagged under #4966.
