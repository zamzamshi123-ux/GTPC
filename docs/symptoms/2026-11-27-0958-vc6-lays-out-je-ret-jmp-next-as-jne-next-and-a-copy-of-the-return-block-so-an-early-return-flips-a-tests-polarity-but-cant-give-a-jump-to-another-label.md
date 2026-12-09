# VC6 lays out `je RET; jmp NEXT` as `jne NEXT` and a copy of the return block, so an early return flips a test's polarity but can't give a jump to another label

Family: flow

**Symptom:** a VC6 arm ends in the original with a conditional jump and then an unconditional jump to a label that isn't
the return block, and ours cross-jumps the arm's tail into another arm's. PlaneSectorStreamRead (763310, #2864,
babinwor.c) is the case. The exe's left world arm ends `add esp, 10h; mov [esi+8], eax; test eax, eax; jne 763492`
(the right section) `; jmp 76352e`, and 76352e is the `fail:` label itself (`mov eax, [esi+8]; test; je 76359d`),
the target of the arm's own FindChunk failure too. 76359d is the shared return-NULL tail (`pop` ×3; `xor eax, eax`;
`pop ebx`; `add esp`; `ret`). Main has the arm's test as an empty then-arm and `else { goto fail; }`, tagged (main's
babinwor.c:727-734), and plain it's 28 lines off.

**Try:** know what an early return does there before writing one (epm, 2026-11-27, no PR; scratch compiles of
babinwor.c on VC6, zsrv's scratch `fm/epm/d/`, `w2.py` for the forms, `v/exe763310.s` the exe's listing).

- **The rule.** VC6 lays out a conditional jump to a return block followed by an unconditional jump, `je RET; jmp
  NEXT`, as `jne NEXT` plus an inline copy of the return block (the epilogue's tail duplication,
  [11-27-0612](2026-11-27-0612-vc6-copies-the-epilogue-into-each-final-arm-so-returning-a-pointer-in-every-arm-adds-a-colouring-use-per-block-with-the-same-code.md)).
  So `if (!planeSector->leftSubTree) return NULL;` at the end of the world arm (the same behaviour, since `fail` does
  nothing more with a NULL leftSubTree) compiles to `test; jne right;` and then the epilogue in the arm (`pop` ×4,
  `add esp`, `ret`, with no `xor`, as eax is already 0). The polarity is right, and the arm's tail is no longer
  cross-jumped into the plane arm's. But the arm holds an epilogue copy, not `jmp fail`, and the copy isn't
  cross-jumped back into any shared tail, as copies are made after cross-jumping.
- **What `jmp fail` needs.** The exe's jump goes to fail's first instruction, a reload of leftSubTree from memory, so
  the arm's IL must be a goto to `fail` that isn't folded into the conditional jump: an else block holding only `goto
  fail` with an empty then-arm (main's form), or a then-block that cross-jumps into all of fail's code (a copy of the
  cleanup, not readable).

| PlaneSectorStreamRead form (`w2.py`) | lines off |
|-|-|
| main's (tagged) | 0 |
| plain | 28 |
| the world arm ends `return NULL;` | 100 |
| both left arms end `return NULL;` | 100 |
| that and `if (rightSubTree) return planeSector;` before fail | 121 |
| each right arm ends `if (!right) goto fail; return planeSector;`, plain left | 64 (68 with main's arm) |
| the final test inverted, `if (rightSubTree) { return planeSector; }` | 66 (118 with main's arm) |

No readable form gives `jne right; jmp fail`, and #2864 stays as it is.

epm checked two more tags for the same lever, and neither has one. For _rwD3D9RWSetRenderState (7fe420, #2462) the
epilogue copy is a back-end layout step and doesn't enter the front end's inline node count: the helper's shapes
measured 74 to 78 nodes (nested ifs 76; both tests as braced early `return;` 78, unbraced 74; one early, one nested
75), all 702 lines off and all over VC6's 40-node free limit, so `return;` costs +1 node and dropping a `{ }` block
-2, as tools/vc6-inline.py's table has it. For _rpD3D9VertexDeclarationInstTangent (754e20, #3024) the x arm sits in
the triangle loop ahead of the y and z blocks, where a `return` ends the function and a `continue` skips y and z,
and the one `return size;` comes after cp is out of scope, so there's no per-arm return to write.
