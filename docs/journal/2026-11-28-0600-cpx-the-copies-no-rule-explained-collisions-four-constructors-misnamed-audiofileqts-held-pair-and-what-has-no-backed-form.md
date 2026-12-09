# 2026-11-28: #3751 (cpx) the copies no rule explained: Collision's four constructors misnamed, AudioFileQT's held pair, AEVorbisDecoder's waiting anchor, and what has no backed form

**Asked (maintainer, 2026-11-28):** the final build comes from the sources and the original tools only. Take the inline
copies that none of the rules found so far explains (cpo2's, cpo3's and rst's lists), find with black-box units on
cl 13 the rule that puts each of the original's copies where it is, write it down, land the backed source change where
there is one, and say what has no backed form.

**Answer:**
- **Landed, same bytes:** copies out of order (seq2) **391 → 386**, own functions out of place 17 = 17, LINK 7 image
  **216,980 → 215,717** bytes differ (patched **214,937 → 213,674**), `.bss` order the same.
  - **Collision.obj, 7 → 4:** the four `mov eax, ecx; ret` constructors at 4119c0, 414d60, 417f00 and 417f10 are named in
    cl 13's emission order (`config/matched/` only): CColLine(), CStoredCollPoly(), CColSphere(), CColBox().
  - **AudioFileQT.obj, 1 → 0:** loadQuickTime and Initialise are defined after the destructor, ahead of their callees,
    so they wait as the original's do, and `??_G` comes out at 4e7c50.
  - **AEVorbisDecoder.obj, 1 → 0:** the constructor is defined first, ahead of the four callbacks it stores. It waits
    on them and comes out last, as the original's 5026b0, and `??_G` follows it, as 502700, because the anchor is the
    first-defined vtable store even when it waits.
- Rules written: docs/symptoms/2026-11-28-0533-cpx-a-g-that-waits-* (a waiting `??_G` marks the end of pass 1, so own
  functions after it were held) and 2026-11-28-0533-cpx-a-virtual-inline-after-* (Bmx's two virtuals; template copies
  used only by held functions).
- No backed form: Bmx's FindWheelWidth and BlowUpCar, AEWMADecoder's `??_G` with
  Func502ee0, AEStaticChannel_PC's `??_G` (precompiled header), MemoryMgr's six, watercannon's four (precompiled
  CVector()), Game.obj's four (they're real `vector<const CTask *>` copies, not stubs).

## Per case

| object | original | rule | landed | copies |
|-|-|-|-|-|
| Collision | four identical `8b c1 c3` constructors, nothing refers to any of them | misnamed (std's rule) | names in emission order | 7 → 4 |
| AudioFileQT | `??_G` ahead of loadQuickTime and Initialise | a waiting `??_G` ends pass 1; those two were held | definitions ahead of StartQuickTime and GetMovieMedia | 1 → 0 |
| AEStaticChannel_PC | `??_G` ahead of SynchPlayback and Service | the same; they're the only CTimer users, so a precompiled inline held them | none: a bound for the `.pch` (Timer.h later) | 1 |
| AEWMADecoder | `??_G` ahead of Initialise and Func502ee0 | the same; Initialise could be held, Func502ee0 (empty) can't | none: moving Initialise puts Func502ee0 out of place | 1 |
| AEVorbisDecoder | destructor first, constructor and `??_G` last | the anchor is the first-defined vtable store, even when it waits (v1, v2) | the constructor first, ahead of its callbacks | 1 → 0 |
| Bmx | FindWheelWidth, BlowUpCar after GetFrameOffset | a virtual's body parsed after the anchor is written at its place (b2, b3) | none: Android and libGTASA have them in class | 2 |
| MemoryMgr | CStack run, then GetMemorySize/BlockSize/BlockId, after freeAlignPC | templates used only by held functions come out at the end of pass 1 (m3); the statics aren't explained | none | 6 |
| watercannon | both constructors and destructors at the head | CWaterCannon()'s place depends on the `.pch` (the black box without one holds it to the end, the build after UpdateOne) | none: precompiled CVector() (rst's lead) | 2 |
| Game | 4 of `vector<const CTask *>`'s copies among own functions | template copies come ahead of their first compiled user (m1) | none | 4 |

### Collision

cpo2 had the four as pinned by `vector ctor iterator` references. They aren't: ProcessColModels' static arrays
(`aSpheresA`, `aSpheresB`, `aLinesA`) take a guard bit each, but with empty constructors cl writes no `??_H` call
(the original's 4185c0 shows only the guard tests and two atexit registrations), no object of ours refers to any of the
four from a non-debug section, and the original has no absolute or relative reference to any of the four addresses.
So std's `idgrp.py` renames them (7 → 4), and in emission order the names fit the DWARF too: CColLine() is
user-declared (libGTASA's ColLine.h:20), so its copy is at ColLine.h's place at the head, and the other three are
implicit (ColBox.h, StoredCollPoly.h and ColSphere.h have no constructor in libGTASA), each at its first user's slot.
The four left in Collision.obj (`operator/`, CMatrix(), GetUp and `operator*=`) are Vector.h's and matrix.h's precompiled copies.

### AudioFileQT

The rule (w2-w4): with the constructor first and an out-of-line destructor after it, `??_G` calls a function defined
after the vtable's first store and waits to the end of pass 1; held functions come after it. In the original,
loadQuickTime (4e7c70) and Initialise (4e7cb0) come after `??_G`, so both were held. loadQuickTime calls StartQuickTime
and Initialise calls GetMovieMedia and GetSoundDescription; defined ahead of them (after the destructor, with
loadQuickTime next to unloadQuickTime), both wait. The four prototypes that order needs are file-local. QuickTime is PC
only, so the original's layout is the evidence (as osw's CGamma in #4273). std left this one as "prototypes nothing
backs" (docs/journal/2026-11-27-1700-std-*): it's the maintainer's call whether the layout backs them.

### AEVorbisDecoder

The original has the destructor first (5023f0), the constructor last (5026b0) and `??_G` after it (502700). With the
destructor defined first it's the anchor and `??_G` follows it (v1), which is ours; an `inline` destructor (stb2's
candidate) was tried in the build and comes out after `??_G`, as a copy. v2: with the constructor defined first and
taking the address of a callback defined after it, the constructor waits to the end, the destructor comes out first,
and `??_G` still follows the constructor. AEVorbisDecoder's constructor stores vorbisReadCB, vorbisCloseCB,
vorbisSeekCB and vorbisTellCB, so defined first (with their four prototypes, file-local) it gives the original's order
with the same bytes. PC only: the layout is the evidence.

### What has no backed form

- **Bmx:** b1-b3. In the class, all four come right after the constructor; defined in Bmx.cpp after GetFrameOffset
  (`inline` or not), FindWheelWidth and BlowUpCar come where the original has them. But Android's Bmx.h defines all four
  in class, libGTASA's line table has their code at Bmx.h:42-45 and binds them weak, so that'd be invented.
- **AEWMADecoder:** Initialise ahead of GetAudioStreamNumber would wait, but Func502ee0 (502ee0, `ret 8`, unreferenced)
  comes after Initialise in the original, and an empty function can't wait. It isn't AEWaterCannonAudioEntity.obj's
  either (that object's first copy is UpdateParameters).
- **AEStaticChannel_PC:** SynchPlayback and Service call nothing defined later, and they're the unit's only
  CTimer::GetTimeInMilliseconds users: a precompiled inline held them, so the original's `.pch` had that inline past
  their offsets (docs/symptoms/2026-11-25-1428-*). That's a bound for the precompiled header, already in std's notes.
- **MemoryMgr:** m3 gives the CStack run's place (a template used only by held functions comes out at the end of pass
  1), but ours has the CStack copies in pass 2, ahead of PushMemId, and in-class statics still come out at the head.
  libGTASA has the three in class (MemoryHeap.h:126, :128, :129) and private. Lead: MemoryHeap.h reached by the
  original's precompiled header.
- **watercannon:** wc1 (no `.pch`) gives CAEWaterCannonAudioEntity() at the head, ~CWaterCannon at the global and
  CWaterCannon() at the end; the build gives the constructors after UpdateOne. The original has all four at the head, so
  CWaterCannon() didn't wait: the precompiled CVector() lead (rst).
- **Game.obj's four:** 53c4d0 calls `operator delete` and returns `ret 8`, which is `allocator<const CTask *>::deallocate`,
  so these are the template's copies, not stubs (stb2, std). PedAttractor.obj comes later in the link, so LINK took
  Game.obj's. Template copies come out right ahead of their first compiled user (m1), so in the original something
  compiled at TidyUpMemory's and ShutDownForRestart's places used the vector; PC's bytes there don't. CGame::Shutdown at
  libGTASA's place (Game.cpp:728, after Initialise) was tried: it waits, and its round comes out when it's compiled, so
  nothing moved.

## Measured

| main 3757acc6e | main | this |
|-|-|-|
| build.py | matches | matches |
| copies out of order (seq2) | 391 in 104 objects | **386** in 102 |
| own functions out of place | 17 | 17 |
| `.text` in place | 0x3fa1ad (95.42%) | 0x3fa650 (95.45%) |
| LINK 7 image, bytes differ (patched) | 216,980 (214,937) | **215,717** (213,674) |

No header is touched, so no count window moves (AudioFileQT.cpp has no count-fragile function).

Kit: scratchpad/cpx/, backed up to ~/.cache/gtasa-maintainer/cpx/: `measure.sh` and `quick.sh` (build, seq2, per-object
diff), `cc.py` (cl 13 black box), `pcc.py` (the same with a `.pch` of a header), `refs.py` (which objects refer to a
name), `mvqt.py`, `mvgame.py`, and the black boxes in `t/` (b1-b3 Bmx, w1-w4 and v1 `??_G`, m1-m3 MemoryMgr, wc1
watercannon).
