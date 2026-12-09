# How far a call's pushes rise among the float stores before it moves with code ahead of an earlier call

Folded into docs/decompiling.md#the-scheduler on 2026-11-15.

Family: order

**Symptom:** a block of independent float stores (`fld; fmul; fadd; fstp` each) ends in a call with constant arguments,
and the original has the call's pushes a few stores into the block where yours has them near the end, or the reverse.
The instructions and the frame are the same. `CRenderer::ScanWorld` (554fe0) is 147 bytes off that way in its second
`CWorldScan::ScanWorld` call (the original's pushes after the second of ten stores, ours after the seventh), and
`CCam::Process_DW_PlaneCam1` (51c760, 68) and `Process_DW_PlaneCam2` (51cc30, 18) have the same kind of spot before
their second `ProcessLineOfSight`.

**Seen**, in scratch files compiled with cl 13.00.9466 at `/O2 /Gy /GX /MT`: a copy of ScanWorld's frustum code (a
13-point initialiser, the points 5 to 12 worked out with `CVector` operators, a transform call, ten stores of
`p.x / 50.0f + 60.0f`, a call, ten stores of `p.x / 200.0f + 15.0f`, a call), counting the stores in the last block
before its first push:

| Change | Stores before the first push |
|---|---|
| as written | 0 |
| without the four `*= 0.2f` pairs | 4 |
| without the four `CVector` products | 4 |
| without the four plain copies (`frustumPoints[7] = frustumPoints[5]` ...) | 2 |
| without the products, the `*= 0.2f` lines and the copies | 0 |
| a simpler start (members assigned one by one, no `CVector`) | 3 |
| 0 to 15 declarations ahead of the last call's callback | 0 at each |
| without the global store between the transform and the first block | 0 |

So it isn't the callback's symbol number, and it doesn't rise or fall steadily with the amount of earlier code. In
ScanWorld itself, 1 to 5 stores to distinct globals near the top leave the pushes where they were (after the seventh).

**Try:** nothing in the block itself moves them (the drafts' comments list brackets, locals, declaration order and the
statements around the call). Look for a difference in the code *before the previous call*: an extra or missing
statement, a copy written another way. Pads to move it would be a FAKEMATCH, as they don't explain the original.
