# `merge sunk` cross-jumps run in instruction order and walk through labels

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** three copies of one tail (two arms of an `if`/`else` and an arm further up that jumps to the same end
label). The original keeps the earlier arm's first instructions and jumps into the middle of the later copy (only the
`sub esp, 8; fstp; call` part shared), where ours sends the earlier arm whole into the later copy's first instruction.
In `CWorldScan::ScanWorld` (72cae0) the left edge's i == iHighestY `Floor(leftValue - leftDelta)` does this, and the
right edge's twin merges whole in both.

**Try:** read the `blocks ... merge sunk` lines in order. The jump optimiser (C2 `10755fcc`) walks the instructions in
order and tries `sunk` (`1075353a`) on each `jmp` as it reaches it; `sunk` collects the instructions before the jump and
before its label, each walk going back through labels (`10753652` stops at C2's instruction kinds 23, 24, 26 and 16, at
some calls, or after 30 instructions), and merges what matches from the end. So the earlier jump merges first and takes
the whole copy; to share only the tail, the later pair (the two arms) has to merge first, which leaves a label at the
tail for the earlier jump to land on. When the original has that, the earlier jump didn't merge on the first pass:
look for what kept its label from being the end label then.
