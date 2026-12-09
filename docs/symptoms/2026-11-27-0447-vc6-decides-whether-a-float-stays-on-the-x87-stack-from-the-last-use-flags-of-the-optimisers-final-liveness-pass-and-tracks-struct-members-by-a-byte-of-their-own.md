# VC6 decides whether a float stays on the x87 stack from the last-use flags of the optimiser's final liveness pass, and tracks struct members by a byte of their own

Family: floats

**Symptom:** a VC6 function has the original's instructions except that one float is stored to its frame slot and
read back as a memory operand where ours keeps it on the x87 stack, or the other way round. Brackets, temporary numbers,
member order and scheduler cuts don't move it. `_rpD3D9VertexDeclarationInstTangent` (754e20, #3024) is the case: the
SDK object stores the x block's cp.y (`fstp [cp.y]; fld st(0); fabs ... fdivr [1.0]; fmul [cp.y]`) and keeps cp.x,
where plain reads give `fsubp; fld st(1); fabs` with cp.y kept. Main gets it with a volatile read
(main's d3d9vertexdeclaration.c:1629-1637, `*(volatile RwReal *)&cp.y * (1.0f / cp.x)`).

**Try:** look for the liveness of the value, not its number. x87 (round 8, 2026-11-27, no PR) found the pass by
knocking passes out of a patched copy of the logging C2.DLL on a toy that reproduces plain and the exe exactly
(zsrv's scratch `fm/x87`: `hk/pt.py VA:HEX ... | restore` patches only a worktree's logging C2; the IDB with the new
names is `ida/x87v6/C2.DLL.i64`, with NOTES.md):

- **Where it isn't.** 23 post-optimiser passes taken out one at a time (the lowering, the colouring's seven, the fp
  peephole driver) leave the x block alone. v6s (same round) had already shown the home is independent of temporary
  numbers: 40 forms of 1 to 8 nested whole-RHS pairs ahead of the cross product move every later tv by +1 to +8 (the
  log shows 688 to 691 for three pairs) and all give plain's 29 lines. 20 to 40 pairs only move the 82-node scheduler
  cut. VC6's colour log has no x87 ranges for this function at all, and the then-arm still reads the field symbol
  `_cp+4` in the commute lines.
- **Where it is.** Of the 17 calls inside the global optimiser's main (1073e1a3), NOPed one at a time, only the
  *second* call of 10724be6 (call site 1073e7dd, the last pass before the optimiser's clean-up) changes it. With that
  call gone, plain's x block becomes the exe's (the integer code changes too, so only the toy's x87 shape tells).
  10724be6 is a liveness and dead-store pass: a block dataflow fixpoint (blocks walked last to first), then a backward
  walk of every tuple that sets operand flag `+17h` bit `10h` ("the value is needed after this point") on every use
  and definition. The x87 code generator reads those flags to decide whether a float it just computed stays on the
  stack or is stored and re-read.
- **Struct members aren't in the block sets.** Locals and temporaries use per-block bitsets. A field symbol (symbol
  `+20h` non-zero) has a byte of its own at `+48h` (1 dead, 0 live), set live once per function and then carried from
  block to block in block-list order while the blocks are walked last to first. So a block's bottom state for a member
  is the top state of the block after it in the list: a fall-through approximation that can depend on which block
  follows which. A use marks every member it contains live.
- **The toys (t4.c).** Making cp.y really live past the x arm (`tc[5] = cp.y;` at the head of the y block, in an
  `if`, or in an `else`) gives the opposite of the exe: cp.x stored, cp.y kept. An unrelated block between the arm and
  the y block, or the y block's cross product written y first, gives plain. A struct copy of cp after the arm spills
  and reorders the cross product.

So the exe's shape is plain's IL with a different last-use answer for cp.y at the x arm, the one the first liveness
run leaves. Every natural text reads cp.y only in the arm and then redefines it in the y block's cross product, so
the member walk says dead and keeps it on the stack. #3024 stays open, and the closest readable form is still v6n's
then-arm `const RwReal det = cp.x;` (25 lines against plain's 29,
[11-26-1001](2026-11-26-1001-vc6-a-named-copy-of-a-value-changed-in-place-moves-colour-priorities-the-x87-home-is-a-stack-slot-decision-and-locals-have-scheduler-node-costs.md)).

To find which VC6 pass owns a shape: ret-patch whole passes from the list in vc6main_CompileFunctions, then NOP the
optimiser main's calls one at a time. 40 compiles of a toy take about 4 minutes. Always restore and `cmp` the C2.DLL
before a real compile.
