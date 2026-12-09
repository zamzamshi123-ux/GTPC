# 2026-11-29: #3751 (cpo7) census, the bytes outside `.text`, the compact-over-patched gap, and 502ee0 is AddAudioEvent

**Asked (maintainer):** for the final build from sources and the original tools only (LINK 7.0):
1. a census of main by cause and owner, with image bytes;
2. a precise account of the ~6 KB "outside every object's `.text`" and of the ~2,900 bytes by which the compact image is worse than the patched one;
3. three next work packages;
4. anything small and clearly backed, landed on the way.

On #3751:
- the census, with points 1 and 2: [7259949826](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7259949826);
- the packages: [7260354499](https://github.com/Almamu/gtasa-pc-matching/issues/3751#issuecomment-7260354499);
- the landing: #4381.

## Done

### Census, main 243b43836 (after #4372)

- build `matches`, and so does the ld relink.
- seq2: **182 copies** and **4 own functions** (StencilShadows 2, TaskAnims 1, Timer 1).
- LINK 7 image: **38,141** bytes differ against the compact exe and **36,595** against the patched one.
- `.text` 99.31% in place, `.rdata` 99.68% (Radar's 8665c0), `.data` 100%.

The tables by owner and by cause are in the comment. They add up exactly because imgattr2 (below) gives every byte an owner.

Since then, #4376 (watercannon, -2 copies) and own4's #4377 (own 4 → 0) have merged. On main 5b06bb15b it's **179 copies, 0 own, 31,597 / 30,051**.

### The bytes outside every object's `.text`: shifted runs' pads, not SecuROM

imgattr's `<other:nontext>` was 4,482 bytes (4,717 counted byte by byte, as some are references):
- **3,772 are alignment pads.** Both the original and LINK fill the space between functions with `0x90`. A pad belongs to no contribution, so imgattr skipped it. In a shifted run, the pads land under other code and differ. They belong to the run's object, in proportion to its shift:
  - pathfind 381, IplStore 245, streaming 222, TaskAnims 201, script 155, Camera 154, script10 144, script12 138, EventHandler 117, Events 113, and so on;
  - they go to 0 with their run.
- **945 are data:**
  - Radar's misplaced `.rdata` block (634) and 66 `.data` bytes pointing into it;
  - TaskAnims' vtable slots of its moved functions (99);
  - single vtable or pointer slots in 25 other objects (1-31 each).
- **Only 42 are a refused SecuROM slot's tail** (4072e0's).
- cpo5's "in the area of the SecuROM pass's moved bodies" (976d19b1c) was these pads at a time when MemoryMgr's and streaming's runs were still shifted.

### The compact-over-patched gap: five refused dual functions (1,546 bytes, 2,904 on 976d19b1c)

**Why the two builds differ.** A function the SecuROM pass refuses keeps cl's code in its slot:
- the compact build sends all 204 pass functions through the pass, so a refused **dual** function differs across its whole body from SecuROM's re-encoding;
- the patched build doesn't pass the 194 dual functions that have patch bytes: they're cl's code as linked, so only the moved rel32 differs.

**Measured per slot** (gap.py): compact 4,817, patched 3,269, gap 1,548 (whole exe 1,546). Five refused dual functions make up all of it:

| refused | its object | compact / patched bytes | cause |
|-|-|-|-|
| 444530 | gangwars | 619 / 2 | `CGeneral::GetRandomNumberInRange(int,int)` 407180 → 407110, in streaming's run |
| 4652d0 | script | 437 / 2 | `CEntity::GetIsStatic` 4633e0 → 4633d0, script's run |
| 4650f0 | script | 294 / 2 | **absolute** `push 0x4650a0` / `push 0x4634c0` (CDecisionMaker's `eh vector` ctor/dtor, shifted +0x10/+0x30) |
| 452090 | pathfind | 172 / 1 | `These2NodesAreAdjacent` 44d230 → 44d250, pathfind's run |
| 407dd0 | streaming | 86 / 9 | `CPopulation::IsCarInCarGroup` 406f50 → 406f30, streaming's run |

**The other eight refusals:**
- they cost the same in both builds (±2);
- four wait on a shifted callee (4654b0, 40a150, 440b90 and 405fa0, the last on QuadTree's `~CQuadTreeNode` -0x40);
- 44de00 is an equivalent function, refused in both builds;
- three (4650a0, 4072e0 and 44e1a0) are themselves shifted.

**What fixes them.** Every refusal traces to a moved function: by rel32, by an absolute push, or by being shifted itself. So they vanish once streaming's, script's, pathfind's and QuadTree's runs are in place. securom.py needs nothing for the final link.

**Optional, for measurement only:** if the pass wrote its re-encoding even where the only differences are relocated targets, the compact image would stop counting those bytes twice. It isn't needed, since the final link needs 0 refusals anyway.

### Landed: 502ee0 is CAEWaterCannonAudioEntity::AddAudioEvent (gen2's lead, #3750 7259119294)

**Evidence.**
- 502ee0 was AEWMADecoder.cpp's `Func502ee0` (`ret 8`, unreferenced).
- libGTASA's DWARF (`../gtasa-android/tools/defsites.py lib/armeabi-v7a/libGTASA.so AEWaterCannonAudioEntity.cpp`, checked here) defines `_ZN25CAEWaterCannonAudioEntity13AddAudioEventEiR7CVector` at **AEWaterCannonAudioEntity.cpp:69**, between Terminate (:57) and UpdateParameters (:99). Android's file has it empty, in the same place.
- 502ee0 is directly ahead of UpdateParameters (502ef0), the first function of AEWaterCannonAudioEntity.obj.

**The change.**
- AddAudioEvent is defined at its DWARF place, with a comment.
- 502ee0's row moves from AEWMADecoder to AEWaterCannonAudioEntity in functions.csv's unit, labels and matched. The symbol is `?AddAudioEvent@CAEWaterCannonAudioEntity@@QAEXHAAVCVector@@@Z`, so tAudioEvent is an int here, as the header has it. This is the #4236 pattern.
- AEWMADecoder.cpp's Initialise is defined right after FillBuffer, the order AEWaveDecoder.cpp and AEVorbisDecoder.cpp have. Its call to the later GetAudioStreamNumber holds it past `??_G` (502c40), where the original has it (502c60).
- Both files are PC-only or Android-backed: no FAKEMATCH, no header change, no new include.

**Measured, against main 5b06bb15b:**
- build `matches`, and so does the ld relink;
- seq2 copies **179 → 178**: AEWMADecoder's `??_G` is now in place, and nothing new is out of place;
- own 0 = 0;
- LINK 7 image **31,597 → 30,928** (patched **30,051 → 29,382**), -669;
- `.text` objects at the original's address 826 → 827;
- `.bss` is the same in all 473 objects.
- No header changed, so no other unit's counts move. try-func `--all` covers the two files' own.
- The gates are in the pull request.

## Learned

- imgattr's `nontext` bucket is mostly pads. Charge a pad to the contribution it follows (imgattr2), or the per-object table is short by about 10%.
- Objects with image bytes and no copy out of order (PlayerPed, Physical, PedIntelligence, AEGlobalWeaponAudioEntity, Vector) are COMDAT copies of theirs sitting in a neighbour's shifted run. For example, PlayerPed's 5f6340-5f63f0 are in PedGroup's run behind CPedTaskPair().
- A refusal's cost depends on the build: about 1-9 bytes in the patched build and the whole body in the compact one. That holds for dual functions only.

## Next

The three packages (on #3751):
- **WP-I:** stub identities by DWARF in script, phones, AnimManager and TimeCycle. Up to 10 copies, ≈1.7 KB, plus 730 compact-only bytes.
- **WP-G:** generated members in AEDataStream and AEStaticChannel_PC. 3 copies, ≈700 bytes.
- **WP-V:** include lines for Vehicle.h's and PtrList.h's copies in TaskCar, Heli and Entity. 3 copies, ≈500-800 bytes.

The rulings doc75 lists stay the maintainer's.

Kit: `~/.cache/gtasa-maintainer/cpo7/`:
- imgattr2.py (pads and data to their object);
- nontext.py (the outside-`.text` breakdown);
- gap.py (compact against patched per pass slot);
- own7.py (the census tables);
- s2diff.py, s2obj.py;
- l7copy.sh (keeps LINK's two exes);
- measure.sh and gates.sh.
