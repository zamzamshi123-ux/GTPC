# An inline copy in the wrong object is a use written out, or a use the original didn't have

Family: tools

**Symptom:** after #3834, `link7.py --compare` still had 19 .text COMDATs that LINK 7.0 would take from another object
than the one whose run holds them in the original (#3751). Each is a header inline's copy. cl 13 emits the copy in every
object that uses the inline, even when every use is expanded: PlayerPed.cpp's copies of CWeaponInfo::GetWeaponAmmo,
GetAccuracy and GetMeleeCombo (608ee0-608f40) have no callers anywhere in the exe. So the copy's place says which
objects used the inline and which didn't, whatever the code they compiled to.

There are two directions:
- **The home object didn't emit it.** Its source reads what the inline returns in place. Look for the inline's body
  written out: a member read, a flag set, `RemoveModel(index + RESOURCE_ID_IFP)` after the index was stepped down.
- **An earlier object emitted it.** Its source uses the inline where the original didn't. The original wrote the body
  out there, or used another inline that gives the same bytes.

**What was found:** 12 of the 19 were placed with the same bytes, each backed by the copy's place plus one more thing:
- *libGTASA's DWARF*:
  - `CWeapon::CWeapon()` has SetFirstPersonWeaponMode inlined on its own line (Weapon.h:84).
  - `CAnimNameDescriptor::CAnimNameDescriptor()` has Clear inlined.
  - CEventSoundQuiet has private members and no friend, so `CEvent::GetSoundLevel` has to use the getter.
  - Android's text has none of these three: Almamu/gtasa-android-matching#2709.
- *An expansion in the home object's text*: streaming.cpp's RemoveLeastUsedModel, Physical.cpp's two
  `bWasPostponed = false`, script11.cpp's turn speed read, and TaskAttack.cpp's reload flag test as `GetReloadAnim()`.
  The last one also removed FAKEMATCH #2814 there: with it, the `GetWeaponState()` getter matches.
- *A same-bytes alternative in the earlier object*:
  - CustomCarEnvMapPipeline.cpp's MagnitudeSqr, which its comment already listed as giving the same bytes.
  - World.cpp's 2D sum written out. With Diff at function level, as libGTASA's DWARF declares it, the sum matches too,
    which removed two FAKEMATCH #2933 tags.
  - BaseModelInfo.cpp's flag set, replay.cpp's GetTextureKeyArray, and streaming.cpp's forward read.
- *A declaration*: Android's `~CAEMP3BankLoader()`. Without it, the implicit destructor was a copy in
  AEAudioHardwarePC.cpp.

**Not placed (7):**
- *GetAnimLoopStart and GetAnimLoopEnd* (608f00, 608f20) are the minigun reads in CPlayerPed::ProcessControl.
  Either one written as `GetAnimLoopX(false)` keeps the bytes. Both together pop y early in the later
  `vec2DMoveSpeed.Magnitude()`: 10 bytes, the x87 budget of
  [2026-11-11-1723](2026-11-11-1723-a-squares-kept-operand-is-a-function-wide-budget-spent-in-source-order.md).
  `(0)` and an if/return body don't help, and nothing backed was found that the original spent less on before that site.
- *GetShopLoaded* (463710): it's in script.cpp's run, but nothing in script.cpp reads `ms_shopLoaded` (the exe's only
  reference outside shopping.cpp is script10.cpp's). The use compiled to no code, so there is nothing to write as the call.
- *CTimer::GetTimeStepInSecondsNonClipped* (5328a0, Entity.cpp's). script.cpp and Camera.cpp reach it only through
  GetTimeElapsedInMillisecondsNonClipped. Writing that one as `(ms_fTimeStepNonClipped / 50.0f) * 1000.0f` keeps every
  byte, and the stray goes. Android's form without the brackets changes 4633b0's copy. But CHandShaker::Process stops
  waiting for the precompiled header's inline, and Camera.cpp goes from 68 to 82 functions out of place. The original's
  Process did wait, so it was left as it is. Timer.h's place in the precompiled header is still open
  ([2026-11-22-2046](2026-11-22-2046-cl-13-compiles-the-precompiled-headers-inlines-at-the-end-of-the-unit-and-their-users-wait-for-them.md)).
- *DPadUp/Down/LeftJustDown*: their copies are interleaved with Pad.cpp's own JustUp functions (53ee60-53eee0). Yet
  CPlayerPed::ProcessControl inlines DPadDownJustDown and calls DPadUpJustDown, so they're header inlines. No Pad.cpp
  code expands them, and the interleaving isn't explained.

**A cost that stayed:** CWeapon() calling SetFirstPersonWeaponMode, which is declared below it in the class, makes
savegame_overlay.cpp's CPed::Load and CPlayerPed::Load wait (25 to 27 out of place). With the setter declared first,
they don't, so the wait comes from the declaration order. The DWARF has the setter below the constructor (Weapon.h:110
against :84). It's kept for the DWARF, with the cost noted.

**Try:**
- Before changing the source, check that the copy has no caller: a copy with no callers can only be there because some
  use emitted it.
- Then weigh the evidence. libGTASA's DWARF nests each inline inside its caller and is good evidence (constructors
  especially). The absence of an inlined subroutine isn't: clang drops one whose code folded into another row
  (CBaseModelInfo::Init has no SetOwnsColModel either).
- A use written as a call can spend a function's x87 budget. Try each use on its own before concluding a form is wrong.
- An inline that calls another inline can change which functions wait. Compare the object's order (`link7.py --compare`'s
  out-of-place count, per object) before and after, not only the bytes.
