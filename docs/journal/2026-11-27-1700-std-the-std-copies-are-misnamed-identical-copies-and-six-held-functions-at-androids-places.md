# 2026-11-27: #3750/#3751 (std) the `<std>` copies are misnamed identical copies, and six units' held functions at Android's places

**Asked (maintainer, 2026-11-27):** the final build comes from the sources and the original tools alone, so every
inline copy has to come out in the original's order under LINK 7.0. Take two causes of cpo's census (#3750
7216644711): the `<std>` copies (AEUserRadioTrackManager.obj above all: the original has `allocator<tUserTrackInfo *>`
ahead of `allocator<char>`), and the implicit members (43): where each comes out against the original, and which
backed change moves it.

**Answer:**
- **The `<std>` order isn't a source order.** cl 13 always writes `allocator<char>`'s copies first, as `<stdexcept>`'s
  `logic_error` instantiates `basic_string<char>` before any vector (black-box units: use order, definition order, a
  global vector, `<string>` first, `<vector>` in a precompiled header all give the same). The original's
  "`allocator<tUserTrackInfo *>` first" is our naming: `allocator<char>()` and `allocator<tUserTrackInfo *>()` are
  both `mov eax, ecx; ret`, as are both `deallocate`s, the copy constructors, `_String_val`'s and `_Vector_val`'s
  constructors and the `_Destroy`/`_Destroy_range`s, and nothing calls them by name. LINK lays out the same bytes either
  way. `config/matched/` now names them in cl's emission order (symptom
  [11-27-1700](../symptoms/2026-11-27-1700-a-byte-identical-copy-nothing-calls-by-name-is-misnamed-not-misplaced-so-name-it-by-cls-emission-order.md)).
  The same holds for ColModel's `CSphere()`/`CBox()` and TimeCycle's `CColourSet()`/`CTimeCycleBox()`.
- **The rest of AEUserRadioTrackManager.obj was a held function**: the original has the first run of std copies
  (4f3360-4f35a0) ahead of InitializeUtrax, so InitializeUtrax waited. Defined ahead of readSaUtraxDat, which it
  calls, it does (the file is PC only, so the original's layout under the emission model is the evidence).
- **Implicit members and `??_G`s:** five units come right with their functions at Android's places (each move is a
  forward call or a first user that the model says waits):

| unit | change (Android's .cpp) | what comes out where the original has it |
|-|-|-|
| AEAudioChannel.cpp | SetVolume after the destructor (:36), SetFrequencyScalingFactor after ConvertFromMsToBytes (:103) | `??_G` at 4d7c00, then the two held functions |
| EmergencyPed.cpp | ProcessControl right after the constructor (:11), ahead of MedicAI and FiremanAI | `??_G` at 5de3e0, then ProcessControl |
| ColModel.cpp | `CBoundingBox()` first (:10) | `CBox()` and `CSphere()` at 40f010/40f020, ahead of CCollisionData's |
| handlingMgr.cpp | `cHandlingDataMgr()` after FindExactWord (:64) | the three implicit handling-data constructors at 6f4fa0-6f4fc0 |
| AnimBlendHierarchy.cpp | the destructor and Shutdown after the constructor (:17, :22), RemoveAnimSequences after GetSequenceBlock (:110) | CAnimBlendSequence's vector deleting destructor at 4cf590; RemoveAnimSequences, `~`, Shutdown at the end, a pass apart |

**Measured** (cpo's measure.sh; ord4-style `.bss` dump with tpl's bssdump.py):

| | main edfceda33 | this PR |
|-|-|-|
| build.py | matches | matches |
| copies out of order (seq2) | 876 in 140 objects | **833** in 136 |
| own functions out of place (`link7.py --compare`) | 18 in 12 | 18 in 12 |
| `.text` in place | 0x3d5739 (91.98%) | 0x3d662e (92.07%) |
| `build.py --link-only --link7`, compact | 400,348 bytes differ | **396,409** |
| the same, patched | 397,053 | **392,902** |
| `.bss` (symbol order per object) | | 0 objects differ |

Per object: AEUserRadioTrackManager 34 → 1, TimeCycle 4 → 2, handlingMgr 3 → 0, ColModel 3 → 1, AEAudioChannel,
EmergencyPed and AnimBlendHierarchy 1 → 0; none worse. On f5373deff (before #4256) the source moves alone took the
census from 1,041 to 1,011 and gave the whole image difference (446,483 → 442,546); the renaming took it to 998 and
left the image as it was. No header changed, so no count window moves.

## Method (scratch `std/`, backed up in `~/.cache/gtasa-maintainer/std/`)

- `idgrp.py SEQ.json`: per object, the copies with the same bytes (relocation fields masked, targets by name) that no
  relocation in another section names; renaming them in emission order, and the census it gives. `apply_ren.py`
  writes the renaming into `config/matched/` (symbol column only, sizes checked).
- `near.sh SRC REGEX`: tpl's unit.py listing around a copy. `t/s1-s8.cpp`, `t/p1.cpp` (with `pv.h` precompiled) and
  `t/m1-m3.cpp`: the std and member-constructor black boxes.

## Left, by cause

- **AEUserRadioTrackManager.obj's last one** is `CAEDataStream`'s `??_G`, LINK's from AEDataStream.obj.
- **Held functions whose hold isn't backed:**
  - AEStaticChannel_PC.cpp: SynchPlayback and Service wait in the original, and they're its only CTimer users, so
    it's a precompiled inline's hold (pchc's), not definition order. Android's order alone doesn't hold them.
  - AudioFileQT.cpp: loadQuickTime and Initialise wait in the original. Defined ahead of StartQuickTime, GetMovieMedia
    and GetSoundDescription they would, but that needs prototypes nothing backs (PC only).
  - AEWMADecoder.cpp: Initialise and the empty Func502ee0 both wait; an empty function can't, so it's a stub (stb's).
  - CopPed.cpp and AEVorbisDecoder.cpp: the `??_G` sits after ProcessControl, or after the constructor, where the
    anchor rule puts it elsewhere; not worked out.
- **Implicit members in objects with bigger other causes**: garages (CGarage's pair, 68 copies out of order there),
  Trailer, TaskAnims, font's CFontRenderState `operator=`, replay's CPlayerPedData `operator=`, weather, Placeable,
  Collision (CStoredCollPoly, CColBox, CColSphere), Ped (3), Automobile, script (stb's). Most sit among include-order
  and precompiled-copy runs (inc's and pchc's).
- **Game.obj's four `vector<const CTask *>` copies** (53c4d0-53c540, among own functions in the original) are tiny
  (`ret` and `jmp`-to-delete shapes, like EmptyGameFunction at 53c530): probably stubs at those places, not copies.
- **PedAttractor.obj's three `_Ptr_cat`s** would also rename (8 → 7), but their names follow the element types'
  declaration order on purpose (docs/symptoms/2026-11-07-1509-*), so they stay.

Gates: see the pull request.
