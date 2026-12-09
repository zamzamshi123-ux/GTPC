# 2026-11-09: the rest of roadblocks.cpp (#54)

## Done

- `CRoadBlocks::GenerateRoadBlockPedsForCar` (461170) matches with Android's body and five changes: each `case` sets
  `copType`, `modelId`, then `bCarIsVan`; `default` clears `bCarIsVan`; the gang test is `aGangStrengths[i] > 0`; the two
  ped flags are set before the removal time; and `CPlaceable::SetOrientation` is written out (FAKEMATCH #1279, as the
  original inlines it here).
- Three drafts, each with what differs and what was tried in its comment:
  - `GetRoadBlockNodeInfo` (460ee0), 7 bytes off. One `VecAlongRoadBlock.z = 0` store is scheduled one instruction
    early.
  - `CreateRoadBlockBetween2Points` (4619c0). The calls match in order, but the frame is 0x18 bytes larger.
  - `GenerateRoadBlocks` (4629e0). Same code, but a different block layout, and ListNode sits in another register.
- `roadblocks.h` declares `GenerateRoadBlocks`, `CreateRoadBlockBetween2Points` and `GetRoadBlockNodeInfo`.

## Learned

- Three symptoms, staged in `docs/symptoms/`:
  - one caller inlining what PC's header has out of line;
  - `fild` followed by `fsub 128.0`, a subtraction written in float;
  - two arms sharing their final call only when it's the last statement in both.
- In `CreateRoadBlockBetween2Points`, the original keeps `BoundBoxMax` in the slot `Diff` used before, which is where
  the extra 0x18 bytes come from. Making `Diff` a temporary or a block-scoped local didn't give it.

## Next

- The drafts. For `CreateRoadBlockBetween2Points`, the frame first: something there is a temporary in the original
  and a named local in ours, probably the bounding-box copies.
