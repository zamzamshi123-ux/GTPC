# 2026-11-15: c1num, the locals-class (c1) numbers of UpdateCarAI and UpdateCarOnRails

**Done**
- 41da30 `CCarAI::UpdateCarAI` (8 bytes): #2532 said one more held c1 number from KILLPED_FARAWAY to
  APPROACHPLAYER_FARAWAY fixes both of its last pairings (41f137, 41f788). Measured with a no-code probe (symptom
  2026-11-15-0057-*): it does, but it turns DO_DRIVEBY_CLOSE's y term round (41f63a), which only takes a net shift of
  0. The probes match the whole function with +1 / +3 / +1 at three places (before APPROACHPLAYER_CLOSE, between it
  and DO_DRIVEBY_CLOSE, before ESCORT), and +1 before ESCORT alone leaves 4 bytes. No natural form found for any of
  them; notes in the draft's comment.
- 436540 `CCarCtrl::UpdateCarOnRails`: listed what the c1 class holds at its peak (86 before the late pass, 64 would
  drop its third pool): 20 are the ten FindLinkPointer calls' Link parameters and split members, 16 the two
  SetMoveSpeed(CVector(0, 0, 0)) statements, 4 CalcCurvePoint's CVector constructor parameters, the rest split
  members. Passing OldLink/NewLink as locals drops a pool of C2 temporaries but not the c1 peak, and changes the code.
- 430050 was matched by simsched (#2544); 5ea220 was claimed by solo94.

**Next**
- 41da30: look for one statement form that holds a c1 symbol BEFORE the Sqrt's GetPosition() temporaries in
  APPROACHPLAYER_CLOSE and ESCORT's close case (both are FindPlayerCoors cases ending in
  JoinCarWithRoadSystemGotoCoors), as one shift there and none after would fit all three sites.
- Helpers (pool kit with W paths set, variant runner with per-line replacements and block addresses, c1 event lister):
  /home/owner/.cache/gtasa-pc/helpers/c1num/.
