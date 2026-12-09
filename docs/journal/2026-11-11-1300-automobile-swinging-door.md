# The car doors' ProcessSwingingDoor

## Done

- `CAutomobile::ProcessSwingingDoor` (6a9d70, #273) matches, with FAKEMATCH #1640: `orien` is set by three
  assignments, not Android's `{0.0f, 0.0f, 0.0f}`.

## Learned

- The draft was 4 bytes off, in the bonnet's last `DotProduct`, whose x product loaded its operands the other way round.
  Reading the forward vector through `m_pMat`, as ProcessSuspension does, fixed it only with `/DNONMATCHING`. In the
  matching build that gave 365 bytes.
- `orien[0] = orien[1] = orien[2] = 0.0f` fixed the dot product, but it stored `orien[2]` first. Three statements, or
  the chain the other way round, store them in the original's order.
- Run var3.py with `~/a1-pc-env.sh` sourced. Without it every variant comes back empty, which looks like a match.

## Left

- `PlaceOnRoadProperly` (6af420) is still 50 bytes off: the rear's second test. The original keeps HeightFound on the
  x87 stack and stores it straight into `RearPoint.z`. Ours copies the new height through its slot with an integer `mov`.
