# 2026-11-14: zsrv's C2.DLL rules applied to five game drafts (solo51)

**Done:** took the drafts whose comments end in a register choice or an inline verdict, of those zsrv's agents don't
hold (612f90, 6513a0, 695090 and 527fa0 are theirs), and worked each out with the rules of #2446, #2451 and #2452.
No draft matched; each comment says what the rule gives.
- 629920 `CTaskSimpleFight::ProcessPed`: with currentCombo declared ahead of the chainsaw test (the original's code),
  pPed is at prio 44 against the SWING calls' `&m_PedAudioEntity` temporary at 41. One more range in the second SWING
  call's block makes them 43 and 43, which the order breaks the original's way (a probe shows pPed in ebx), but the
  same range costs the zero constant its register.
- 738b20 `CProjectileInfo::Update` and 606ba0 `AddAcquaintanceEvent`: the block frequencies worked out by the estimator
  give the logged weights exactly (0.3125 and 0.021), and the verdicts the original has need one more halving (738b20)
  or a constructor of c 9 or less (606ba0).
- 45f380 `CReplay::PlayBackThisFrameInterpolation`: ScaleAll can't inline at any case of the packet switch, because a
  callee with a loop is weighed from about twice its early.
- Read only, nothing new to write: 60dc50 (the tag search's zero), 71a220 (FirstWord's weight is 0, so it stays in
  memory whatever its priority), 6669d0 and 4c8e60 (more than allocation left).

**Learned:**
- The inliner weighs a small switch by its lowering: a table's case gets 1/2 x 1/N, a chain of subtractions' 1/N, and
  plain compares are an `if` chain (symptom 2026-11-14-1201-cl13s-inliner-*). A one-case switch is the `if`.
- A callee with a loop is weighed from about twice its `early`, whatever the loop's form (symptom
  2026-11-14-1201-a-callee-with-a-loop-*); C2's reason isn't read yet.

**Decided:** no FAKEMATCH and no source change: the probe that fixes 629920's pPed isn't a form, and every natural
form tried left the priorities where they were.

**Next:** 629920 wants a natural statement that references one more range in the second SWING call's block without
taking the zero's register, or three of pPed's points elsewhere; reading what C2 doubles for a loop callee
(`inl_score_site` 10771671) would say whether a cheaper ScaleAll body compiles to 45af40.
