# fm10: CWorld::GetSectorOutOfLine goes (#863)

## Done

- `CRenderer::ConstructPtrList` (553540) and `ScanSectorList_RequestModels` (555900) take their sector with Android's
  `&CWorld::GetSector(BlockX, BlockY)`. cl keeps the call to 407260 there, which is GetSector's own out-of-line copy
  (matched from Collision.cpp, aliased to `sub_407260` in config/aliases/Game/Core/World.csv), so the made-up
  `CWorld::GetSectorOutOfLine`, its declaration in World.h and its Renderer.csv alias are gone. Closes #863.
- Taking the declaration out of World.h flips two pads: Stats.cpp's `CStats::FindCriminalRatingString` (55a210, #1259,
  3 bytes) and PedGroup.cpp's 5f7800 (#1602, 9 bytes). Nothing else in the exe moves (a byte compare against the build
  with the declaration left in, which matches). The pads aren't re-tuned here.

## Tried, not closed (comments on each)

- #1807 (`CEntity::RegisterReference`): Android's test-then-copy still saves the registers ahead of the first `jne`.
- #1793 (`CHeli::TestSniperCollision`): GetRandomTrueFalse returning a byte doesn't move the `pHelis[C]` load.
- #1162 (`CVehicle::SpecialEntityCalcCollisionSteps`): GetMatrix() at every subset of the three sites, brackets,
  `fabsf`, `CMaths::Max`.
- #1803 (QuadTree.cpp): the exe's definition order (FindSector ahead of its callers) doesn't change the inline weight.

## Learned

- An inline whose out-of-line copy has been matched and aliased under its own name can be called by that name from
  callers that keep the call: no second declaration is needed
  (docs/symptoms/2026-11-11-2317-a-made-up-out-of-line-twin-goes-once-the-inlines-copy-is-aliased.md).
- Defining a callee ahead of its caller, in the order the exe has them, doesn't change cl's inline weight for it.
