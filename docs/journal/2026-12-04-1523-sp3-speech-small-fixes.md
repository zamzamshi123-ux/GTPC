# 2026-12-04: speech: fleeing criminals, CJ's after-sex comment, crash comments, the drugged homie's refusal (GTA_FIXES, from SilentPatch, sp3, #5007)

**Done.** Four of SilentPatch's speech fixes, each a line or two of game code, rewritten as plain source under
`GTA_FIXES` (SilentPatch for GTA SA, MIT, by Silent, used with his permission): "criminals running away from cops will
now play their correct dialogue lines instead of screaming" (credited there to iFarbod), "CJ's comments after the
solicitation are no longer forced to the Wisecracking mood", "CJ will now make comments when crashing into another
vehicle while on a motorbike" and "drugged up GSF members will now correctly play a dialogue line refusing to join CJ's
gang". One PR for four small, separate places, all of them who says what and when.

**Cause, in our source and data.**
- *Fleeing criminals.* `CEventHandler::ComputePedToFleeResponse` has the criminal say `CONTEXT_GLOBAL_CRIMINAL_PLEAD`
  and then gives him a `CTaskComplexSmartFleeEntity` with `bScream` true, whose scream replaces the plea. SilentPatch
  pushes false (4b9bb9).
- *After sex.* `CTaskComplexProstituteSolicit::ControlSubTask` sets CJ's mood to WR (wisecracking) and then has him say
  `CONTEXT_GLOBAL_AFTER_SEX`; the line is picked from the mood when it's said, so it always came from WR. SilentPatch
  sets the mood after the line (666a82, 666a9c).
- *Crash comments.* `CAutomobile::VehicleDamage` (and `CBike::VehicleDamage`) has the driver say `CRASH_CAR` or
  `CRASH_BIKE` after hitting another vehicle; a voice without lines for that context says nothing. CJ has no
  `CRASH_BIKE` mapping (`gSpeechContextLookup`'s player entry is -1) but does have `CRASH_GENERIC`'s. SilentPatch
  retries with `CRASH_GENERIC` when the first `Say` fails (6a8254, 6b9145).
- *The drugged homie.* `CPlayerPed::MakeThisPedJoinOurGroup` refuses a drugged-up candidate with
  `Say(CONTEXT_GLOBAL_DRUGGED_IGNORE)` on CJ (`this`), but only the gangs' table maps that context (5 voices): the
  candidate should say it. SilentPatch calls it on the candidate (60c87a).

**The change.** Under `#if defined(GTA_FIXES)`: the flee task's `bScream` is false; the after-sex line comes before the
mood change; the crash comment falls back to `CRASH_GENERIC` when the specific one returns -1 (as SilentPatch's, that
includes a failed probability roll, which then gets a second roll for the generic lines); `pCandidate->Say`.

**Checked** by reading: the four sites, the context mappings (read from `gSpeechContextLookup` with a script) and the
original's bytes at the addresses above. Nothing was played or heard (the headless build has no audio).

**Next.** #5007's list.
