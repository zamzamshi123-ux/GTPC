# 2026-12-04: CJ's chase quotes at 1 star, and the cops' surrender and cover lines (GTA_FIXES, from SilentPatch, spG, #5007)

**Done.** Two of SilentPatch's speech fixes (SilentPatch for GTA SA, MIT, by Silent, used with his permission), "CJ now
shouts his police chase quotes also at 1 wanted level star" and "Cops now use their dialogue lines for ordering CJ to
surrender and asking others to cover them", rewritten as plain source under `GTA_FIXES` in
`CTaskComplexArrestPed::ControlSubTask` (TaskPolice.cpp) and `CTaskComplexKillPedOnFootArmed` (TaskAttack.cpp).

**Cause, in our source.**
- CJ's `CONTEXT_GLOBAL_CHASED` lines are only said as an answer: `CTaskComplexKillPedOnFootArmed::CreateSubTask` has a
  cop chasing the player say `CHASE_FOOT` (more than one cop in pursuit) or `SOLO`, and when the cop's line plays the
  player answers with `CHASED`. At 1 star the cops arrest instead of killing, and `CTaskComplexArrestPed::ControlSubTask`
  says `SOLO` (one cop in pursuit) with no answer, so CJ's chase quotes were next to never heard at 1 star.
- `CTaskComplexKillPedOnFootArmed` says `COVER_ME` (going for cover; the seek case when the ped can't attack yet) and
  `SURROUNDED` (when it starts or keeps shooting) only `if (CPedGroups::GetPedsGroup(pPed))`, a ped with a group to
  shout to. Cops aren't in a ped group, so these lines were never said by them, and `SURROUNDED` is a cops-only context
  in the speech table, so it was never said at all.
  SilentPatch hooks those four `GetPedsGroup` calls (`627587`, `62C96C`, `62CF5A`, `62D21B` in the 1.0 US exe: the
  `SURROUNDED` in `CreateSubTask`, the `COVER_ME` in `CreateNextSubTask`, and `ControlSubTask`'s `COVER_ME` and
  `SURROUNDED`), and the `SOLO` call in `CTaskComplexArrestPed::ControlSubTask` (`68D82F`).

**The change.** Under `#if defined(GTA_FIXES)`:
- `CTaskComplexArrestPed::ControlSubTask`: when the cop's `SOLO` line plays and the player is on foot (some of the lines
  are about running), the player answers with `CHASED`, after the kill task's 3.5 s and with probability 0.6 (SOLO is
  said very often), as SilentPatch has it.
- `CTaskComplexKillPedOnFootArmed`: the four tests call `HasPedsToShoutTo`, which for a cop is "more than one cop is
  after the player" (`FindPlayerWanted()->m_nCopsInPursuit > 1`) and for anyone else the group test as before.
The originals are in the `#else` branches.

**Next.** #5007's list: `PAIN_SPRAYED`, CJ's shooting lines on mouse and keyboard, the passengers' comments on running
peds over.
