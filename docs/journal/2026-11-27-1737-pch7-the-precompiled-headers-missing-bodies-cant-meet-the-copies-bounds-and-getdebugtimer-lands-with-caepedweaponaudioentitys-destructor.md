# 2026-11-27: #3751 (pch7) the precompiled headers' missing bodies can't meet the copies' bounds, and GetDebugTimer lands with ~CAEPedWeaponAudioEntity's destructor

**Asked (maintainer, 2026-11-27):** the final build comes from the sources and the original tools only, and the largest
block left is the precompiled copies (141), the precompiled stubs and streaming.obj's 68 (cpo2's census). pchc fitted
the header list against our headers' current contents, but those lack inlines libGTASA declares: CTimer::GetDebugTimer
(Timer.h:96), CDraw::InitialiseFog (Draw.h:57), CTagManager::CreateTagPipeline (tag.h:56) and the stubs' inlines. Each
missing body shifts every later `.pch` offset, which might be why the bounds contradict each other. Restore the bodies
that libGTASA's DWARF has as a set, re-fit pchc's bounds and re-measure game-wide. Land the set if it improves the
picture, or report what the bounds say.

**Answer:** the hypothesis doesn't hold. The bounds are about the units' own IL, not the `.pch`'s.
- No content change to the `.pch` meets more than about half of the bounds. With bodies added anywhere, at most 102
  of the 330 are met, against 87 now. With about ten one-line bodies' worth of IL, at most 88. With any re-offsetting
  that keeps the records' order, 174. A constant shift of each unit's own IL meets 229
  ([symptom](../symptoms/2026-11-27-1736-the-precompiled-copies-bounds-are-the-units-il-not-the-pchs-so-no-pch-content-change-meets-more-than-half-of-them.md)).
- The three candidate bodies moved the bounds from ok 87 / late 130 / early 113 to 86 / 131 / 112.
- **Landed:** one backed pair with its payment. CTimer::GetDebugTimer goes in Timer.h, and its copy is script.obj's
  4633d0, which was the free stub ScriptReturnZero. `~CAEPedWeaponAudioEntity() {}` gives Ped.h's readers the IL that
  GetDebugTimer's `.pch` shift takes from them. The payment is Streaming.h's SetNext and SetPrev declarations, which PC
  has no function for.
  - On main b4e3f4b52: copies out of order **596 → 587**, own functions out of place 18 = 18. On 839ed275d it was
    619 → 610.
  - The LINK 7 image is **worse by about 360 bytes**: 287,855 → 288,217 differ (compact), 284,165 → 284,526
    (patched), and `.text` in place 0x3f1342 → 0x3f1225. On 839ed275d it was 308,435 → 308,788 and 304,745 → 305,097. Script.obj's and Ped.obj's new copies now sit at their
    original names' places. But the regions around them are out of order, so their neighbours moved by 0x10. Collision's
    and AERadioTrackManager's precompiled copies come 0x56 later against their units' records, and their bounds wanted
    them earlier.
  - `.bss` is the same in all 473 objects. On b747ec54c, the count windows with the change are the same as without it
    for every count-fragile function (Camera 51a740 -8..+0, ControllerConfig 52fe10 -8..+2, Stats 55a780 -8..+0, PedGroup 5f8180 -4..+1, train 6f8170
    -2..+8, EventHandler 4c2610 -8..+8 within the mapped range).

## Done

- **The set** (trials T1 to T5, on b747ec54c, measured with cpo2's seq2 and `link7.py --compare`):

  | trial | copies | own | build |
  |-|-|-|-|
  | main | 624 | 18 | matches |
  | T1: GetDebugTimer, InitialiseFog, CreateTagPipeline with uses | 599 | 45 | 5 count-fragile functions differ |
  | T2: T1 + `~CAEPedWeaponAudioEntity() {}` | 598 | 20 | count |
  | T3: T2 without CreateTagPipeline | 599 | 19 | Camera, ControllerConfig, Stats, PedGroup |
  | T4: GetDebugTimer + the destructor | 614 | 18 | Camera, ControllerConfig, PedGroup |
  | T5: T4 + Streaming.h's SetNext/SetPrev left out | 614 | 18 | matches |

  - Main.obj's 16 copies follow EmptyMainFunction1 (53d480). As `CDraw::InitialiseFog() {}` with a call in Main.cpp,
    Main went 19 → 3. But the call has no evidence, so it would be a FAKEMATCH. Its IL (+0x4f in the `.pch`) also holds
    GenericGameStorage.cpp's DoGameSpecificStuffAfterSucessLoad. Not landed.
  - CreateTagPipeline can't be used anywhere in tag.cpp without a hold. Its record is at 0xbea3 and tag.cpp's functions
    end at 0xb000, so CTagManager::Init went to the end. Not landed.
  - GetDebugTimer alone (+0x56 in the `.pch`) held 11 of World.cpp's and 12 of TaskGangs.cpp's own functions. Their
    Placeable.h GetPosition (ex 0x4c6d) inlines matrix.h's precompiled GetTranslate (0x4c43 → 0x4c99). The destructor
    adds 0xa3 ahead of Placeable.h in Ped.h's readers and gives the room back. This is also stb's "own functions 18 → 43".
- **The landed changes:**
  - Timer.h: `static uint32 GetDebugTimer() { return 0; }` at the DWARF's place, after GetOldTimeStep.
  - script.cpp: `Timer = CTimer::GetDebugTimer();` in CTheScripts::Process. It's backed by the DWARF's no-location
    `UInt32 Timer` (script.cpp:3823), under the maintainer's ruling that such a local backs a header inline's use.
    ScriptReturnZero goes, and 4633d0's row is renamed `?GetDebugTimer@CTimer@@SAIXZ`.
  - AEPedWeaponAudioEntity.h: `~CAEPedWeaponAudioEntity() {}` after the constructor. libGTASA's DWARF has it at :46, not
    artificial, and Android's header has this body (cpo2's maintainer item 3).
  - Streaming.h: CStreamingInfo::SetNext and SetPrev's declarations are left out. Android has them for its
    SortRequests and PC has neither (streaming.cpp's note). They are 4 symbols against GetDebugTimer's 3.

## What the bounds say now (on T5)

- ok 87, late 130, early 113. The ceilings are the same, at 101, 173 and 228 (the symptom).
- The units that a single shift of their own IL fits whole want it in both directions:
  - longer: AESoundManager +0x9a0 (24 of 26), AECollisionAudioEntity +0x1152 (9 of 9), Collision +0xdd4 (7 of 7);
  - shorter: PC_PlantsMgr -0x11c3 (6 of 6), IplStore -0x5777 (9 of 20), streaming -0x4461 (8 of 31).

  So each unit's IL ahead of its copies differs from the original's by its own amount: its headers' bodies, and which
  of its headers the original precompiled. The list and the `.pch`'s bodies can't make up for it.
- The stubs give lower bounds of the same kind. Tag.obj has its stub first, so the original's tag.cpp had at least
  0x2fa0 more IL ahead of its functions than ours. GenericGameStorage.cpp has only 0x24 of room left above
  GetTranslate.

## Next

- Main's EmptyMainFunction1 as InitialiseFog needs a use with evidence, or the maintainer's ruling on a FAKEMATCH call,
  and room in GenericGameStorage.cpp (0x24 against InitialiseFog's 0x4f).
- Per unit, find what makes its own IL longer or shorter than the original's: `unitfit.py`'s shift, then the unit's
  headers' DWARF bodies, as here. The whole-unit fits (AESoundManager, AECollisionAudioEntity, Collision,
  PC_PlantsMgr) are the cleanest leads.
- Scratch: scratchpad/pch7/, backed up to ~/.cache/gtasa-maintainer/pch7/ (`fit.py`, `fit2.py`, `unitfit.py`,
  `cmpseq.py`, `gaps.py`, `missing.py`, `measure.sh`, `gates.sh`, the measure logs and bounds files).

Gates (on b4e3f4b52 + this): build.py `matches` (original 23343eaae1b8ec10, patched as config), `try-func.py --all`
0 failed, `--nonmatching --link-only` built, check-relocation 0 bytes with no pointer, `link7.py --nonmatching --check`
0, `gen-ide.py --check` 0, `check-build-tools.py` 0 problems.
