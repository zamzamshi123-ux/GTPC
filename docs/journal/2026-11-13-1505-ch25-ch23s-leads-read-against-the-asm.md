# 2026-11-13: ch23's count-lowering variants read against the original's asm (ch25)

Follows 2026-11-13-1445 (ProcessLineOfSight's match, its own pull request). Nothing matches in this one: five
drafts get the forms the asm shows and a verdict on each generated variant.

**Done**

| draft | ch23's variant | is it what the asm shows? | kept |
|---|---|---|---|
| `CProjectileInfo::Update` (738b20, #329) | particle `for` as a `while`, 204 to 180 | no: the loop compiles the same; the count fell because the flare's `SetPosition` stopped inlining, and the original has it inline | pProjInfo assigned ahead of the active test (the original stores it before the `je`) |
| `CCarCtrl::PickNextNodeRandomly` (42de80, #27) | `MAX(0, LanesToChooseFrom - 1)` as an assignment and an `if`, 461 to 449 | no: the original has the MAX's branchless form | the lane change as an if/else (`inc al` / `dec al` arms in the original), 358 to 343 |
| `CVehicleModelInfo::PreprocessHierarchy` (4c8e60, #96) | the wheel block's arms swapped, 80 to 79 | yes: the original jumps on the bit set and falls into the clone | the swap, and `(flags & 0x200000) && pParentCloneAtomic` in that order |
| `CustomPipeRenderCB` (5d9900, #225) | `transScale.y` stored ahead of `.x`, 154 to 153 | no: the original stores x, then y, in both blocks | nothing |
| `CPlayerPed::FindWeaponLockOnTarget` (60dc50, #243) | vecForward member by member, 60 to 36 | no (ch23's own verdict) | pPad's NULL as an `else` after the two type tests: the pad's `cmp eax, esi; push esi`, 47 to 45 |

- `CWorld::TestForBuildingsOnTopOfEachOther` (563950, #174): the empty variadic `CDebug::DebugLog` with `&posn`
  keeps the vector's stores, but with an address handed on cl reloads `pNode->GetNextPtr()` after the inner loop
  and the original doesn't, so it isn't the form. In its comment.
- Counts are differing instructions of this session's sequence diff (cam4's `sd.py` with relocated displacements
  normalised), so they're lower than ch23's for the same code.
- `CTrain::ProcessControl` (6f86a0) wasn't reached.

**Learned** (docs/symptoms/2026-11-13-1505-*, two files)

- A zero register the original still uses at a test and an argument ahead of a pointer's first real assignment
  means the pointer's NULL comes last, in an `else`: an initialiser ends the constant's live range at the copy.
- A `for` as a `while` changes the inline verdicts of calls further down, so a generated loop variant has to be
  diffed against the base compile first: what moved may be a callee, not the loop.
- Of five variants read, one was the form (the arm swap, where the block layout is there to check). The other four
  lowered a count by re-aligning or by shortening ours, as ch23's symptom file says.

**Decided**

- Forms kept only where the original's instructions at that statement are that form's. No tags: none is bent to
  suit cl. Three differ from Android's text (for the maintainer's Android issue, if its binary agrees): the lane
  change's if/else in PickNextNodeRandomly, PreprocessHierarchy's wheel block with the clone first and its last
  test with the flag first, and pPad's NULL as an `else` in FindWeaponLockOnTarget (PC's own function there).

**Next**

- 60dc50: the tag search's zero (five `false`s pushed from esi, which is then pBestTag's NULL), by the pad's
  reasoning: something keeps the constant live from the first argument to pBestTag's assignment.
- 4c8e60: the zero in ebp from ahead of `assoc.pObject == NULL` to the wheel block; the same question.
- 738b20: the inline verdict of `GetRandomNumberInRange(0, 100)` (ch14's note), and i * 9 scaled in each address.
- 42de80: the first loop keeps its counter in ecx over FindSequenceElement's two arms; a counter per loop moves
  only stack offsets.
