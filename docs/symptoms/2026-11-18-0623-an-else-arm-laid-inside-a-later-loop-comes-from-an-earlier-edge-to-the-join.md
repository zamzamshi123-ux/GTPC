# An else arm laid inside a later loop comes from an earlier edge into the code after it

Family: flow

**Symptom:** a block reached only from tests before a loop (an else arm, an early exit) is laid inside the loop's span,
right after an arm's `jmp` to the loop test or latch. cl lays it after the whole loop, or keeps it right after its test.

**Try:** cl 13's late layout pass gives this layout. It takes a `jmp L` with other code between it and L, and moves that
code to just after the first unconditional `jmp` that comes after L in the layout. So in the order before that pass, the
block has to lie between a `jmp` and the code it jumps to. The reverse postorder (a jcc's target walked first) only puts
it there if that code was reached earlier by another edge. A scanner over the matched functions (a block whose
predecessors all come before a loop's header, laid between the header and the latch, in no loop itself) found 11 such
functions (one of them RenderWare's). Each one I read has that edge:
- The else arm rejoins the code before the loop: `CStreaming::AddToLoadedVehiclesList` (408000), `HandlePadButtonDown`
  (7448b0), `CClothesBuilder::CreateSkinnedClump` (5a69d0), `CBoat::IsVertexAffectedByWake` (6f0f50).
- The else arm leaves by `goto` past the loop, inside an outer `if` whose false edge reaches the loop first:
  `CPhysical::ProcessCollision` (54dfb0, `else { ...; goto ShiftDone; }` in `if (bDoPreCheckAtFullSpeed)`).
- An early exit from an earlier loop is moved after that loop's latch by the loop pass:
  `CPathFind::DoPathSearch` (4515d0).

`CRoadBlocks::GenerateRoadBlocks` (4629e0) had no such edge. Its outer test is the first branch. Adding one with a test
that only the optimiser folds, after the walk, gave the original's layout: `bool bTrue = true; if (bTrue) { if (A && B)
{ init } else { store; goto Script; } }` before the batch (FAKEMATCH #3175). `if (1)` and `if (true)` are folded by the
front end and don't add the edge.
