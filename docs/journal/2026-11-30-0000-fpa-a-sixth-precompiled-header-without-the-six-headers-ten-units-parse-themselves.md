# 2026-11-30: #3751 (fpa) a sixth precompiled header without the six headers ten units parse themselves

**Asked (maintainer, cpo9's package A, #3751
[7263331437](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7263331437)):** fit package A's
objects (Control, script, streaming, Events) to the original's copy order, backed forms first, then the smallest tagged
form, for LINK 7 linking from sources alone (#4308).

**Answer:** the "late" precompiled rows of package A aren't late once the unit parses the header itself. The original's
copies of CutsceneMgr.h's, weather.h's, tag.h's, entryexits.h's, Streaming.h's and shopping.h's inlines sit in these
objects exactly where the units' own include lines put those headers if they aren't precompiled. So a sixth precompiled
header, **precompiled_short.h**, precompiled_tlate.h's list without those six, places 18 copies with include lines
fitted to the copy runs, untagged, and nothing invented. It's a **draft** (#4420), as the standing approval names a 4th
header (pcl's 5th, #4411, went the same way).

**Why the unit-side forms couldn't do it.** Under the offset merge (docs/symptoms/2026-11-27-1142-*) a precompiled copy
comes after every own record whose `ex` offset is below its `.pch` offset. script.obj's EnableStreaming (463520) sits
after PedIntelligence.h's FindTaskPrimaryByType and nullsub_236, about 180 KB of the unit's own IL in, while its `.pch`
offset is under 0x6800: ilw's floors (#3750 7261871189) say no include order or body move gets there. But script.cpp
includes Streaming.h right after PedIntelligence.h and nullsub_236, and nullsub_237 is defined right after that line:
with the header parsed by the unit, EnableStreaming's copy comes out there. The same holds for the others:

| object | copy (original) | include line, as the original's run has it |
|-|-|-|
| script | EnableStreaming (463520) | Streaming.h, already after PedIntelligence.h and nullsub_236 |
| script | DisableAllEntryExits, GetShopLoaded (463700, 463710) | entryexits.h and shopping.h after TaskCarAccessories.h (SetIsWarpingPedIntoCar 4636f0), ahead of LoadMonitor.h (EnableAmbientCrime 463720) |
| script10 | RequestScript, HasScriptLoaded, GetNumItemsInShop, GetItemInShop (46a570-46a5c0) | Streaming.h and shopping.h after TaskCarAccessories.h (46a560), ahead of TaskSeekEntity.h (46a5d0) |
| gamelogic | ClearEntryExitStack (441200) | entryexits.h after PostEffects.h (EffectsOff 4411f0), last ahead of the own functions |
| pickups | IsCutsceneLoaded (454a60) | CutsceneMgr.h last (after GetWeaponInfo 454a50, the run's end) |
| script6 | SetProcessingCutscene (489400) | CutsceneMgr.h ahead of credits.h (AreCreditsDone 489410) |
| script7 | SetUsesCollisionRecords (48b540) ahead of WasCutsceneSkipped, SetMissionDoesntRequireAnimations | CutsceneMgr.h next to Streaming.h, after Ped.h |
| script12 | GetCutsceneOffset, GetNumTagged (4746f0, 474700) | CutsceneMgr.h and tag.h after gangwars.h (4746e0), the run's end |
| World | GetCutsceneObject (563120) | CutsceneMgr.h after TaskAttack.h (GetTargetVehicle 563110) |
| Events | IsRaining (4abf50) | weather.h after TaskCollisionResponse.h (4abf40) |

AnimManager.cpp (on the tlate header before) gets four copies in place with no change to the unit: CAnimBlendHierarchy's
GetLinkPtr and SetLinkPtr, CAnimBlock() and CAnimBlock::SetName (4d3850-4d38b0). Timer.h stays where the tlate header
has it: script12's IsCamTrackScriptRunning and IsCamMoveScriptRunning (474870, 4748a0) need it there, and the units
from precompiled.h (gamelogic, script10, pickups, World, script6, script7, Events) keep their other copies with it.

**What stays where it was, and why:**
- **Changing precompiled_tlate.h itself** gives the same copies, but carai.cpp's UpdateCarAI (41da30) differs by 4
  bytes (its count), so the tlate header and its other units (carai, cheat, record, AERadioTrackManager,
  AEStaticChannel_PC) stay as they are.
- **shopping.cpp** gets GetPriceSectionName (49aa70) in place under the new header with Streaming.h after shopping.h,
  but its `.bss` changes (CShopping's statics reorder once the unit parses shopping.h), so it stays on precompiled.h.
- **entryexits.cpp**: SetFlag in place, but three own functions go out (held), and Rect.h's and Vector2D.h's copies
  stay out. Not that.
- **pickups' WeaponGroupSharesAmmo** (454920, Weapon.h ahead of Physical.h): Weapon.h first puts it in place but sends
  CPickup::IsPickUpCloseEnoughForObjects (454c70, own) out. Not that.
- **script.obj's EnableControlsScript** (4633a0) stays out, as on main. The original's run has CRGBA's precompiled copies
  (463360, 463370), CCamera::ForceCinemaCam (463390), CPad::EnableControlsScript, then the precompiled CTimer ones
  (4633b0, 4633d0). With only entryexits.h, Streaming.h and shopping.h out of the list (this PR's first form), Camera.h
  and Pad.h first behind an IL-only AEPedWeaponAudioEntity.h line put it in place (ForceCinemaCam at `ex` 0x5063 above
  CRGBA::operator='s `.pch` 0x4e20, EnableControlsScript at 0x91cd below GetTimeElapsedInMillisecondsNonClipped's
  0x9332). Taking CutsceneMgr.h, weather.h and tag.h out too lowers the Timer copies to 0x8b26, and Pad.h's IL from
  ForceCinemaCam to EnableControlsScript is 0x416a, so the window is empty. Six copies beat one, so that line and its
  FAKEMATCH (#4414, closed) are out.

**Measured** on main 00c24c5bc (with #4419), against this branch merged onto it:

| | main | this |
|-|-|-|
| build | matches | matches |
| copies out of order (seq2) | 132 in 38 objects | **113** in 33 objects |
| own functions out of place | 0 | 0 |
| LINK 7 image, bytes differ (compact / patched) | 10,500 / 9,071 | **7,632 / 6,209** |
| `.bss` (bssdump) | | 0 of 473 objects differ |

By object: script 8 → 5 (EnableControlsScript and the two stubs, nullsub_236 and nullsub_238), script10 6 → 2
(CustomCarPlatingAvailable and CQuaternion(float ×4)), script12 3 → 1 (DotProduct(CVector2D)), pickups 2 → 1
(WeaponGroupSharesAmmo), AnimManager 9 → 5, gamelogic, script6, script7, World and Events 1 → 0.
`count-windows.py --shifts -2:2`: all 19 fragile functions match at 0 with main's rooms (4e6f60 -2..+0, 52fe10 -1..+2,
5f8180 -2..+1, the rest -2..+2); none of the ten units has one. All gates pass on the merged tree.

The PR's first form (only entryexits.h, Streaming.h and shopping.h out, for script, script10, gamelogic and AnimManager,
with the EnableControlsScript line) measured 139 → 126 copies and 11,912 / 10,481 → 9,840 / 8,853 on 15d9cba16.

**Kit:** cpo9's (seq2, imgattr2, cen, mkbyobj, bssdump) and pchc's gatherall.py, which reads a unit's `ex` and `.pch`
offsets in about 13 seconds without a build: that's how the EnableControlsScript window was measured. Backed up to
~/.cache/gtasa-maintainer/fpa/.

**Next:** the same lever may reach package B's precompiled rows that are a precompiled header's copy at a unit's
include place (Camera's CutsceneMgr.h UsesLodMultiplier, Heli's weather.h IsSandStorm, PostEffects' specialfx.h
TriggerCameraFlash, ColStore's GetSize): each unit needs its own measure for `.bss` and counts.
