# A header inline's body goes where the original's copies put it, and one the count keeps out of its header is tagged, but check Android's provenance first

Family: calls

**Symptom:** a header member's inline body is defined in a .cpp (`inline T C::Get() { ... }` after the declaration-only
member), usually from #3259 (hdr2) or #3388 (hd70), which placed bodies there to pay a count or as "its only user". Is
the body in its header in the original, and if so, can it go back?

**Try:** look for the original's out-of-line copy, then measure the count.

- **The copies decide where the body was.** An in-class body's copy comes out among the unit's head copies of that
  header, in class order. A .cpp body's copy comes out among the unit's own functions, in .cpp order. Look up the copy in
  config/matched with its neighbours (biu's `fm/biu/kit/nb.py`). All seven scanner `GetTimer()` copies sit among
  PedIntelligence's head copies in class order, at 5fea30 (ahead of 5fea40 GetClosestEntity), 5fea70, 5feae0, 5feb10,
  5feb60, 5feb90 and 5febd0. libGTASA's DWARF has only the declarations (libGTASA's PedIntelligence.h:106, 222, 296,
  346, 610, 646 and 741) and no definition or inline in any CU, so it says nothing about the bodies (aud84). That makes
  the copy order the evidence, the same class #4190 and #4193 use, and a body moved back is a definition placement,
  like #3388's own payments.
- **Check Android's provenance before citing it.** vtb (#4194) cited Android's in-class bodies as well. They're circular:
  in ../gtasa-android, `git log -S"GetTimer() { return &m_timer; }" -- src/Code/Peds/PedIntelligence.h` finds only
  93f6e70, "PC forms: #2601-#2606 ... (wave 24) (#2607)", which copied PC's forms in. Android's own e43308d declared all
  eight without a body (aud84, re-checked for this file). Android's waves of PC forms can carry our own guesses back,
  so date an Android form with `git log -S` or `-L` before treating it as independent
  ([11-25-1543](2026-11-25-1543-a-declaration-androids-own-first-draft-makes-in-the-same-file-is-at-home-there-so-date-both-sides-with-git-log-l-before-tagging-it.md)).
  CEntityScanner's out-of-line constructor at Android's PedIntelligence.cpp:273 is independent: it came in with b509646
  (2026-10-28, Android's own PedIntelligence pass), before the PC-forms waves.
- **The count decides whether it can go back.** Each body moved into a header adds 2 symbols in every unit that reads the
  header (biu's and vtb's measurements). The tight windows don't take it: PedGroup's
  5f8180 (-4..+1), ControllerConfig's 52fe10 and Stats' 55a780. biu found no move that pays for another.
- **A body the count keeps out of its header is tagged.** It is an inline outside its own header, which stays tagged
  under the 2026-11-24 ruling, so it's debt: `FAKEMATCH (#4195)`, a count-blocked placement. Four scanner `GetTimer()`s
  are there (main's PedIntelligence.cpp:3923-3944, #4196). In-class, all four would be +8 and PedGroup's 5f8180 is 9
  bytes off. #4198 tagged three more the same way:
  - main's Pad.cpp:46-60, `CMousePointerStateHelper::GetLeftAndRightInverted` and `GetUpAndDownInverted` and `CPad::~CPad`.
    The copies at 53ed40, 53ed50 and 53ed60 start Pad.cpp's run, ahead of Pad.h's in-class SetMapPadOneToPadTwo
    (53ed70) and SetDebugCamPC (53ed80). In-class (+6), 52fe10 and 55a780 each differ by 3 bytes.
  - main's Physical.cpp:538, `CPhysical::GetUsesCollisionRecords`. The copy at 5420e0 sits between SetNeverGoStatic (5420c0)
    and FlushCollisionRecords (5420f0). In-class (+2), 5f8180 differs by 9 bytes.
  - main's PedIntelligence.cpp:3209, `CPedIntelligence::GetPedDecisionMakerTypeInGroup`. The copy at 5feca0 sits between
    `CDecisionMakerTypes::GetEventIndex` (5fec90) and GetMentalState (5fecb0). In-class (+2), 5f8180 differs.
- **A body in its own header and class needs no tag, in-class or after the class.** #4197's swaps keep every body in
  its own class, and aud85 ruled them readable even though libGTASA defines two of them after the class. PC's copies fix
  only their order, and the in-class and after-class forms give the same totals (link7 42, own plus copies 1147). This is
  unlike Placeable.h, where the after-class form took #3750 from 42 to 68, so PC's order argued against libGTASA's
  form.
- **Not every misplaced body is the count kind.** `CStreaming::RequestTxd` (main's streaming.cpp:155) has its copy at
  407100, ahead of RequestAnimations' 407120 in class order. In Streaming.h, though, RequestModel (4087e0) is 119 bytes
  off, because cl inlines the precompiled body where the original calls the copy. That is a byte block, not a count
  block, so biu left it untagged for the maintainer.
- **Bodies with no header evidence** stay in their .cpp, as their copies sit among the unit's own functions in .cpp
  order: `CCam::ClipBeta`, `CRenderer::SetupVehiclePedLights`, `CSprite::CheckSpriteBufferLoad`,
  `CWaterLevel::RenderAndEmptyRenderBuffer`, CTaskSimpleCarDrive's AbortIK, GetPedsBopInfo and UpdateBopping,
  PedAttractor.cpp's ten inlines and `CVisibilityPlugins::RenderVehicleCB_ControlRenderMultiPassLOD`.

Leads (biu): Pad.cpp's head block 53ed40-53ef60 interleaves nine of our own Pad.cpp definitions with Pad.h's in-class
copies, in class order, so the copy model says they were Pad.h inlines too (+18). But eight of the nine are never called
in our source, and a header inline gets a copy only where it is used. The copies also give Physical.h's member order
(GetIgnoresExplosions ahead of SetNeverGoStatic, FlushCollisionRecords ahead of GetDamageImpulseMagnitude) and
PedIntelligence.h's (GetPedDecisionMakerTypeInGroup, GetMentalState, AddTaskSecondaryDuck, then the FindTask*
functions; libGTASA's lines 1314, 1328, 1369/1371, 1397, 1419).
