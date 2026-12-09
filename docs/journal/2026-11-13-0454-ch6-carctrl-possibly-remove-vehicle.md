# 2026-11-13: carctrl.cpp's PossiblyRemoveVehicle (ch6)

**Done** (#27): `CCarCtrl::PossiblyRemoveVehicle` (424f80, 1,216 bytes) matches and is accepted.

- The draft was 630 bytes off, with one tail merge the wrong way round and the status in al for the original's cl. It
  had an `else if` between the two status tests, which had fixed another merge. The original tests the status again
  after the first `if` (`jp` to `cmp cl, 3`), so they're Android's two separate `if`s, and with those both merges were
  wrong (926 bytes).
- What turns both round is a `return;` after the last removal, at the function's end, where Android's text has none.
  The five removals before it all have one.

**Learned** (docs/symptoms/2026-11-13-0452-*): the `tail` merge takes the jumps to the exit label in that label's list
order, and a `return` in the function's last block reverses the order for every pair.

**Decided:** the last `return;` isn't tagged: it's what the other five removals of the function say, and the binary's
merges need a jump to the exit from that block. It's a difference from Android's text to raise there.

**Next:** `GenerateCarCreationCoors2` (424210) matches too, in a pull request of its own, as it needs
`CCarPathLink::GetCoors` in pathfind.h for the matching build, which moves three symbol-number pins.
`TestCollisionBetween2MovingRects`, `PickNextNodeToChaseCar`, `CreateConvoy` and `PickNextNodeRandomly` weren't changed.
