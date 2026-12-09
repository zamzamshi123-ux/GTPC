# 2026-11-23: #3751 (cpy) inline copies from another object, and the IAT's last two slots

**Job:** under `link7.py --emulate-order`, the .text copies LINK takes from an earlier object than the original's
(carctrl.cpp's run at 4207a0, `powf`, the DPad JustDowns, GetTimeStepInSecondsNonClipped, GetAnimLoopStart), and
AEPCTrackLoader.cpp's `lstrcatA`/`lstrcpyA` (lnk5's last 2 IAT slots).

**Measured** (`link7.py --emulate-order --compare`, origin/main 35ad2c022 / this branch):

| | main | branch |
|-|-|-|
| .text in place | 9.05%, first drift 4207a0 (carai.cpp's extra copies ahead of carctrl.cpp's) | 9.03%, first drift 460630 (replay.cpp's `ScaleAllForced`, FAKEMATCH #2781, unc's) |
| .rdata / .data | 15.21% from 859f2c / 73.12% from 8d21f8 | the same |
| IAT slots out of the dump's order | 2 | 0 |
| COMDATs from another object (`--compare`'s count) | 7 | 3 |
| functions out of place | 810 (147 objects) | 823 (146): Camera.cpp 68 to 82, AEPCTrackLoader.cpp 1 to 0 |

The .text share is 0x450 bytes lower although the first drift is much later: past 4207a0, main's carai.cpp +0x20 had
put some later inputs back in phase by chance.

**Done, each copy:**
- *carctrl.cpp's run (4207a0).* The `asinf` copy wasn't the problem. carai.cpp (ahead of carctrl.cpp) emitted
  `CMatrix::GetUp` and `CTimer::GetTimeStepInSeconds`, which the original has only from carctrl.cpp (420880, 420b00).
  - GetUp: UpdateCarAI's `GetMatrix().GetUp().z < -0.7f` is now `GetMatrix().zz` (the same bytes, like inl4's
    streaming.cpp `xy`/`yy`).
  - GetTimeStepInSeconds came from `GetTimeElapsedInMilliseconds`, whose body called it. carai.cpp's run has
    GetTimeElapsedInMilliseconds' copy (41bd30) and GetTimeStep's (41bd50) but no GetTimeStepInSeconds. So the body
    didn't call it. Android's expansion `ms_fTimeStep / 50.0f * 1000.0f` folds the constants another way (gangwars.cpp's
    `-1000.0f`, 11 TaskAttack.cpp functions). The member in brackets keeps them, but moves
    CTaskSimpleGunControl::ProcessPed's later MagnitudeSqr (x87 budget: the inline's nested call was part of what it
    spent). `(GetTimeStep() / 50.0f) * 1000.0f` keeps every byte. It's consistent with the copies: every user of the
    inline also writes out GetTimeStep, and carai.cpp's run has it.
- *GetTimeStepInSecondsNonClipped (5328a0).* Timer.h's `(ms_fTimeStepNonClipped / 50.0f) * 1000.0f`, inl4's form,
  now kept. script.cpp's run has GetTimeElapsedInMillisecondsNonClipped (4633b0) and no InSeconds copy, and the original
  has no GetTimeStepNonClipped anywhere, so the member is the only form the copies allow. Revisited with pch3's model:
  the precompiled inline that calls another inline arrived at Camera.cpp's 380th function, the leaf form at its 7th,
  so CHandShaker::Process no longer waits. Camera.cpp's source order was arranged for the old timing (CHandShaker::Process is
  defined after CIdleCam::Init, the original has it right after CHandShaker::Reset). Moving it there keeps every byte,
  but it only gets 82 to 81. The file needs reordering as a whole under the new timing: it's unc's (#3901) and hdr's
  (precompiled header) ground, so it's left for them, at a cost of 14 functions out of place. The original's form is
  the leaf, so a better order has to start from that form, not from the old one.
- *powf (46fff0).* It's a tool fix, not a source one. ld's map gives C names without their underscore, and
  `--emulate-order`'s raw_object looked `_powf` up as it was, so script11.cpp's copy had no place and went to the end
  of its run (the other lookups in link7.py already tried the name without it). The original's 46fff0 (`powf`) and
  470000 (`CMaths::Pow`) are at the start of script11.cpp's run, and config/matched and config/labels have them there
  now (they were Init_overlay.cpp's).
- *WeaponInfo.h's order.* The original's runs of CWeaponInfo copies follow libGTASA's DWARF declaration order:
  PlayerPed.cpp's GetWeaponAmmo, GetAccuracy, GetAnimLoopStart, GetAnimLoopEnd, GetMeleeCombo, and TaskAttack.cpp's
  GetAnimGroup, GetWeaponFireOffset, GetMoveSpeed, GetAnim2FireTime, GetReloadAnim. cl writes the copies out in the
  class's order, not the uses' ([symptom](../symptoms/2026-11-23-0709-a-units-copies-of-one-headers-inlines-come-out-in-the-headers-declaration-order.md)).
  The member functions are in the DWARF's order now: no byte, count or object order changed, and both runs come out
  as the original's.
- *AEPCTrackLoader.cpp's IAT.* In address order, ReadTrackHeader was the unit's first `delete` of a CAEDataStream, so
  cl held it to the end. It turns out only the first function that deletes a class waits. The rest inline the
  scalar deleting destructor in place
  ([symptom](../symptoms/2026-11-23-0709-only-a-units-first-delete-of-a-class-waits-for-its-scalar-deleting-destructor.md)).
  In Android's order (AEMP3TrackLoader.cpp: Initialise, LoadStreamPackTable, LoadTrackLookupTable, GetDataStream),
  with PC's ReadTrackHeader and isCurrentAudioStreamAvailable after it, GetDataStream is held instead. GetDataStream is
  the original's last function, and Initialise waits too. cl then emits all 8 in the original's order with the same
  bytes, and the IAT has the dump's order. No header delete was needed.
- *DPadUp/Down/LeftJustDown (53ee60-53eee0).* The original's copies sit among Pad.cpp's own functions
  (RightShoulder2JustUp, DPadUpJustUp, DPadDownJustUp, SelectJustDown) in Pad.h's declaration order. That's how a
  precompiled header's inlines arrive when the unit defines its functions in the header's order (pch3). So Pad.cpp
  used them, and no object before it did. Pad.cpp wrote their bodies out in CycleCameraModeUp/DownJustDown,
  ConversationYes/NoJustDown and GroupControlForward/BackJustDown (Android's are touch code). All six call the
  accessors now, with the same bytes; which of them the original's called isn't known, only that Up, Down and Left
  each had one. The rows moved from Frontend.cpp to Pad.cpp. Pad.cpp's copies won't be interleaved as the original's
  until Pad.h is precompiled.

**Not placed (3 COMDATs):**
- *GetAnimLoopStart/End* (608f00). The copy order above shows PlayerPed.cpp called both. As calls, the 2D speed
  magnitude still pops y (inl4's 10 bytes). Any one of the minigun condition's other accessor calls written as its
  member read gives the budget back. But CAnimBlendAssociation's members are private in libGTASA's DWARF and ours
  (try-func compiled `pAnim->m_fCurrentTime`, so it hides access errors; build.py refused it). The read the original
  didn't make is somewhere else ahead of the magnitude. Timer.h's forms don't move it.
- *GetShopLoaded* (463710). It's in script.cpp's run between `CEntryExitManager::DisableAllEntryExits` and
  `CLoadMonitor::EnableAmbientCrime`. That's entryexits.h's inline ahead of shopping.h's, where our precompiled header
  list has shopping.h first (a lead for hdr). Neither Android's script.cpp nor ours names CShopping.

**Learned:** the three symptom files, and:
- try-func compiles with private members accessible: check a member-read form with build.py.
- `--compare`'s count of COMDATs from another object misses copies that fall between two objects' runs (carai.cpp's
  two at 4207a0 weren't among its 7), and C names (no address for `_powf`). section_drift's first drift is the better
  guide.

**Gates:** see the pull request.
