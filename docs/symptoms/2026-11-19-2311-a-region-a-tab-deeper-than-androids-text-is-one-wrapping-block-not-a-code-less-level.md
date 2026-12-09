# A region a tab deeper than Android's text is one wrapping block, not a code-less level

Family: flow

**Symptom:** libGTASA's rows put a body one tab deeper than Android's text, with no code for the extra level, and it
reads as a code-less statement round that body. #3445 untagged #2820's teargas `if (1)` in `CProjectileInfo::Update`
(738b20) that way: 847:10, 849:11 and 850:8 are each a tab deeper than Android's text.

**Try:** map the depth over the whole function before reading one body's tab (v2820, #3453). There the extra tab is
region-wide: every row after the active test (778) to the loop's end is one deeper than Android's text, and the rocket
arm (854, then 857:18, 862:27) has the same shape with no lines for an opener. The level belongs to the active test,
which wraps the loop body where Android has `if (!...) continue;`; 778:7 and 778:18 put the member 11 columns after
the condition's start, with no column for a `!`:

```cpp
        if (pProjInfo->m_bProjectileActive)
        {
            if (pProj->m_nPhysicalFlags.bIsInWater)
                pProjInfo->RemoveFXSystem(false);
```

Same bytes. Pin each test's spelling against a sibling statement's depth before counting a tab: this file mixes `if(`
and `if (` (963:10 is `if(` among depth-6 statements at 956/958/961; 849:11 is `if (` above a depth-7 call), and the
teargas type test 839:8 is `if(` at vecTestPos's depth (819:56) with its body one tab below it. So no level is left
for `if (1)`; it stays tagged, as cl needs it (without it, or with only the wrapping block, the function is 3 bytes
longer, 0xd43 against 0xd40).

The DWARF can't settle a code-less level: LLVM drops a lexical block that holds only another block. It can settle a
block with locals: vdep (#3457) took a region as a real block only where libGTASA declares the region's locals in a
lexical block. `BreakObject_c::Init`'s pAtomic to objPos are in one, and Android's early return compiled with r15c gives
8 scope differences against none for the `if (... == rpATOMIC) { ... }` form; `CPopulation::PlaceCouple`'s fRadius,
bFoundGround, fGroundZ, z, pManPed and pWomanPed are at function level, so #3417's `if (couple) { ... }` (6 scope
differences) went back to #2958's early return, same cl bytes. The block added ahead of the statics renamed them
(`?HD@` to `?HE@`), as in [11-16-2352](2026-11-16-2352-a-new-block-renumbers-a-functions-static-locals-and-only-the-full-link-sees-it.md).

**An early return against a wrapping `if (!x)` (aud37, #3981).** The two give cl 13 the same bytes, and a whole body one
tab deeper is the wrap's mark. The test's own row shows it too: the wrap puts the compare at the `!` and the member's
load one column right of it. `CTaskComplexPartner::StreamRequiredAnims` (682310) has `ldrb.w r0, [r4, #0x6e]` at 614:7
and `cmp r0, #0x0` at 614:6, which is `\tif (!m_animsReferenced)`. Every later row is a tab deeper than tal's early
`if (m_animsReferenced) return;` puts it (616:7, 624:8 and :20, 630:5, against :6, :7 and :19, :4), and the
lines from 630 to the closing brace at 635 hold the store and four `}`. The same file's
`CTaskComplexPartnerDeal::StreamRequiredAnims` and `CTaskComplexPartnerGreet::StreamRequiredAnims` already wrapped,
with the same split at 711:7/:6 and 812:7/:6. aud37 spliced the wrapped form: every offset and column but one
(`GetAnimationBlockIndex` at :23 against 622:24) is libGTASA's, the lists are the same and there is one lexical block,
and whole-file try-func kept 682310. It's now `if (!m_animsReferenced) { ... }` (TaskPartner.cpp:372-395).
lds21 (#4000) settled the one column left: the same +1 is on `RemoveStreamedAnims`' 652:24 and on PartnerGreet's 816:24
and 833:24, while PartnerDeal's 715:23 and 732:23 are exactly `\t\t\tint32 blockIndex = `, so it's spacing. It also
gave `RemoveStreamedAnims` an else arm in place of its `return;`, from RemoveAnimBlockRef at 653:4 and both arms'
merged stores at 0:4.

**The DWARF's blocks against an early return (l0m, #4015).** l0m worked rsw12's block-placement class by comparing an
exact splice's lexical blocks with libGTASA's, with the same bytes each time. Each scope below was re-read:

- **No block, so an early return.** `CCarCtrl::ScriptGenerateOneEmergencyServicesCar` (42fbc0) has `pNewCar` (12405)
  at function scope, and its rows are at depth 1: the test at 12403:6, the call at 12405:25 and `if (pNewCar)` at
  12407:6. `if (!CStreaming::HasModelLoaded(ModelIndex)) return false;` and then the declaration give that
  (carctrl.cpp:9221-9223). The splice's column mismatches went from 18 of 28 to none.
  `CPopulation::PlaceMallPedsAsStationaryGroup` (613cd0) went back to Android's early return the same way, as its four
  locals are at function scope.
- **Blocks, so wrapping `if`s instead of `continue`s.** `CTimeCycle::FindTimeCycleBox` (55ffd0) has the loop's `i` in
  one block, `pTestTCBox` in the next, `range` (1490) a block deeper and `DistX`, `DistY`, `DistZ` and `Distance` a
  block below that. `range`'s load is at 1490:30 and the DistX test at 1501:9. Ours had `if (pTestTCBox ==
  pAlreadyFoundBox) continue;` and the box test as another `continue`. `if (pTestTCBox != pAlreadyFoundBox) { float
  range ...; if (box test) { float DistX ... } }` gives both blocks (TimeCycle.cpp:334-340).
- **A block where cl 13 needs the early return: an `else` block.** `CTaskComplexEnterCarAsPassengerTimed::
  CreateFirstSubTask` (640660) has `pTask` (3905) in a block [+0x10,+0xa8), and the `m_iTime` test at 3901:6, a depth
  below the vehicle test's 3895:5 (the file writes `if(`). Android wraps the body in `if (m_pTargetVehicle) {...}`,
  which gives the block but moves PC's NULL return (138 bytes differ under cl 13). An early `return NULL;` followed by
  `else { ... }` gives the same block and PC's bytes (TaskCar.cpp:1506-1516).
- **And where neither fits, a tag.** `CConversationForPed::IsPlayerInPositionForConversation` (43ac40) has `DotPr` at
  function scope and every later test at depth 1, which is Android's flat text. The flat form lays out the distance test
  differently under cl 13 (133 bytes), so the else arm stays, tagged FAKEMATCH (#3818). The function already had that
  #3818 tag in the comment above it (conversations.cpp:847 (at 86bfb9efa)), and l0m's second copy inside it reached
  main, because the fix landed on the branch after the squash. aud41 (#4032) removed the copy. Grep the whole function,
  and the comment block above it, before adding a tag.

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form like that else arm needs no FAKEMATCH tag even where libGTASA differs. The tags named here are history, and the
depth and scope readings are ways to read the original, not reasons to tag.

**A bare block LLVM drops, and a spelling pinned before reading depth (lds22, #4034).** Each scope and row below was
re-read:

- **LLVM drops a lexical block that holds no variables, however many blocks it holds.** In
  `CPlantMgr::_ColEntityCache_Update`, libGTASA's DWARF has the first loop's block [+0x1e,+0x38), the second loop's
  `pEntry` block [+0x38,+0x7a) and the grid's block from +0x86 as siblings at depth 1. Ours nested the grid inside the
  else arm. A bare `{ }` round the else arm's loop gives libGTASA's tree exactly, as the variable-less else block drops
  out, and its rows move a tab deeper, to libGTASA's (the `while` at :4). Column mismatches went from 84 to 72
  (PC_PlantsMgr.cpp:359-363).
- **Pin the file's `if(` or `if (` on a test of known depth first.** `CWeaponInfo::GetWeaponReloadTime` (743d70) has
  its depth-1 tests at 198:5 and 205:10, which is `\tif(` and `\telse if(`, so this file writes `if(`. Its chain's
  tests at 210:6 and 212:11 are then a tab deeper, depth 2, and the DWARF has a block [+0x12,+0x70) holding
  `nMaxReloadSampleTime` (209) and the four inlined `GetReloadSampleTimeA/B` calls (210, 212, 214, 216). Read as
  `if (`, 210:6 looked like depth 1. The declaration, the chain and the return are now in an `else { }` block, and
  every row sits at our `if (` spelling's uniform +1, where the old text mixed 0 and +1 (WeaponInfo.cpp:110-128). The
  rows can't tell `else {` from a bare `{`, and the comment says so.
