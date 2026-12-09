# 2026-11-23: fmc, FAKEMATCH tags blocked only by a count payment

**Asked:** the open FAKEMATCH issues whose natural form is known but couldn't land because a count-fragile function
would move; pay each with backed declarations, includes or class homes, never a pad.

**Which issues are count-blocked** (111 open FAKEMATCH issues on 8784e9a6b, bodies and comments grepped for the
fragile addresses, "count", "window", "symbols"; crY's 2026-11-22 sweep had already compiled each tag's backed form at
every symbol-count shift of its own unit and found none that matches, so a count only blocks a tag where the natural
form keeps its own bytes and moves *another* function):
- #3791, Task.h's ABORT_PRIORITY_* as CTask's anonymous enum (+4 for every Task.h reader): claimed by zsrv's dod3
  (2026-11-23 02:32, part of its #3403 combination), so not taken.
- #2103, ColModel.cpp's DecompressTranslationFloat and ColStore.cpp's CompressTranslationFloat: their place is
  CompressedFloat.h, the header that defines CollisionFloat, but the two bodies cost six symbols in every fragile unit.
  Taken.
- Not count-blocked after all: #3258's CAnimBlendSequence member (the member itself is invented: libGTASA's class has
  none), #3818's GetFadingDirection (Android's form is 21 bytes off in 50adf0 itself), #3382 (`.bss` order, not
  counts), #454 (the GetSlot note is history; the tag is CRope::Update's sum).

## #2103

CompressedFloat.h is in the precompiled header (AnimManager.h reaches it through AnimBlendKeyFrame.h), so the move is
a uniform shift ahead of every unit's own text, the one case where count-windows.py's top-of-file shift is exact.

**Windows** (`count-windows.py --shifts -32:31` on main 8784e9a6b, 32 minutes at 2 jobs): the only top-of-file shift
every fragile function keeps is 0. The nearest misses: -1 (4e6f60, 52fe10), -2 (4e6f60, 5bd830), +2 (49b6a0, 51a740),
+3 and +5 (51a740, 5f8180). So a uniform payment has to bring the total to 0 mod 64 exactly.

```
  5f8180 .............................######.............................  -3 +2
  51a740 .............###....#############.....................########..  -12 +0
  52fe10 ################..#.#.#.#.##..#.#############....##....###...###  -0 +12
  55a780 .###..###.####..#..##.###..######.##.#.##..###.#.....#.##.###...  -5 +0
  4e6f60 ...##########...................########........####............  -0 +7
  5bd830 ################.#.............#################################  -1 +31
  49b6a0 #################################..#############################  -32 +0
```
(the rest keep at least -4..+6).

**Costs** (il-dump on PedGroup.cpp's key, CTaskComplexSequence's constructor, 47811 on main):
- the two bodies in CompressedFloat.h: +6 (47817);
- Android's CLightFx and CLightFxs (specialfx.h:335-371; the DWARF's :269-302, no libGTASA unit defines their
  functions), out of specialfx.cpp, which had both with their data members only: +85 together, CLightFx alone +53,
  CLightFxs alone +32;
- CTagManager::RenderCB and CreateTagPipeline (Android's tag.h:51, :53) and CLoadingScreen::IsPaused and Paused
  (Android's loadingscreen.h:43, :46): +5 together, as header-pool.py costs them;
- CTxdStore::GetTxdHashKey and GetTxdName (the DWARF's TxdStore.h:52, :58) and CAnimBlendAssocGroup::GetGroupId
  (AnimBlendAssocGroup.h:26), none defined by any libGTASA unit: +5.

**First fit, and why it failed:** CompressedFloat.h + CLightFx + tag.h + loadingscreen.h is 6 + 53 + 5 = 64, and
PedGroup's key went to 47875 (3 mod 64, as before). The build then differed by 8 bytes, all in
CAEPoliceScannerAudioEntity::PlayLoadedDialogue (4e6f60: the ecx/edx loads of CTimer::m_snTimeInMilliseconds and
AE_PS_CALL_IT_QUITS_GAP at 4e7156). The unit itself at +64 (63 `extern`s by `/FI`, on main) matches, and so does the
same total with 64 more `extern`s after loadingscreen.h (+128) not. What differs is the precompiled header's *middle*:
with the payment in tag.h and loadingscreen.h, the precompiled symbols from specialfx.h to tag.h moved by 59 and those
from tag.h to loadingscreen.h by 62, not by 0 mod 64. Scratch pads of 58 right after CompressedFloat.h's bodies, or in
specialfx.h at CLightFx's place, both match: the segment between CompressedFloat.h and specialfx.h (+6) doesn't matter
to 4e6f60, what comes after specialfx.h does. So the five symbols went to headers ahead of specialfx.h in the
precompiled header's order: TxdStore.h (+4) and AnimBlendAssocGroup.h (+1, through AnimManager.h).

**Fit:** CompressedFloat.h +6, CLightFx +53, TxdStore.h +4, AnimBlendAssocGroup.h +1 = 64. Every fragile function
matches at 0 under try-func (count-windows.py --shifts 0:0, against main's build).

The rebase onto dod3's #3883 (77 DWARF-only declarations and #3791's CTask enum, PedGroup +62 and Camera +64 on its
own) left the fit as it was: build.py `matches` on the rebased tree.

**`.bss`:** no definition moved (specialfx.cpp still defines m_aLightFxArray, NumActiveLightFxs and backBufferRas where
it did, and CLightFxs stays there with its data members only), and the header additions have no inline bodies to touch
statics; the build matching covers the data.

**Left:** CLightFxs's home is specialfx.h too (Android's :359-371, the DWARF's :291-302), +32 in every unit, for a later
payment. tag.h's RenderCB/CreateTagPipeline and loadingscreen.h's IsPaused/Paused (+5) are still free, but only for a
change that comes after those headers in the precompiled header (see the symptom).

**Gates** (on a73474514 + this branch): build.py `matches`, 23343eaae1b8ec10, the patched exe's sha256 equal,
try-func --all 0 failed, --nonmatching --link-only built, check-relocation 0 bytes with no pointer, link7.py
--nonmatching --check exit 0.
