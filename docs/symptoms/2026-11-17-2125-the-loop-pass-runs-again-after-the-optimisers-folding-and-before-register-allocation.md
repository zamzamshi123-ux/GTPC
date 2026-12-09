# The loop pass runs again after the optimiser's folding and before register allocation

Family: flow

**Symptom:** you have a form that puts a block where the original has it at the reverse postorder (`10735cd3`), using a
test that folds later. By `order regs` the block is back after the loop, as if the walk had never changed.

**Try:** check what the loop pass does on each of its runs, not just the first. Between the reverse postorder and
`order regs`, cl 13's C2 runs the loop pass (`1070ce76`, which moves blocks inside a loop's span that aren't in the loop
to just after it) three times:
1. in `107686ba`, right after the reverse postorder (`1070be63`, `1070bd12`, then `1070ce76` at `10768824`);
2. inside `107355ee`, after its folding (`10734d48` -> `1070d07b` -> `1070ce76`);
3. in `1071c3bd`, before register allocation (`1071c41d`).

The passes between the reverse postorder and `order regs` are `1070be63`, `1070bd12`, `1070ce76`, `10735b8a`, `10714bd5`
and `10714b03` (the end of `107686ba`), then `107355ee`, `1072d87e`, `1071c3bd` and `1071c796`, called from `107bb222`
between `107bb3bf` and `107bb406`. These are their effects, read from a dump of the label order before each call
(hooks of the `order il` kind added to a scratch copy of `tools/patch-c2.py`):
- `1070be63`, `1070bd12`, `10735b8a`, `10714bd5`, `10714b03` and `1072d87e` changed no order on this function or on any
  of the forms below.
- `1070ce76` drops the labels nothing jumps to (the inlined constructors' ones), rotates the init loop, and moves blocks
  that leave a loop out of its span.
- `107355ee` threads (`retarget known` is `107043ad`, reached only through `10734d48` within six calls). It also folds a
  local tested against a constant it was just set to (`ListNode2 = 0; if (ListNode2) goto X;` is still there after the
  first loop pass and gone after `107355ee`), runs if-conversion stage 1 (`1072ed9b`), and then runs the loop pass again.
- `1071c796` adds the edge blocks.

These are gone before the reverse postorder: `if (0) goto X;`, a repeated compare right after the same compare (`if
(pNode->Width) { if (pNode->Width == 0) goto X; ...`), and code after a `continue`.

So a block that leaves a loop and lies inside the loop's span is moved out after every fold, and the last move is the
third run. In `CRoadBlocks::GenerateRoadBlocks` (4629e0), these forms (all invented) put the else store right after the
Width arm at the reverse postorder:
- the else arm as `Probe = 0; if (Probe == 0) { ELSEARM: store } else goto INTOTHEN;`, with `INTOTHEN:` at the then-arm's
  top, so the jcc's target goes into the then-arm and the walk finishes the loop before the store;
- and `if (Probe) goto ELSEARM;` at the end of the Width arm (its `jmp` is the jcc's fall-through, so it reaches the store
  first).

The first loop pass moved the store after the loop. Adding `if (Probe) goto LATCH;` after the store, with `LATCH:` at the
end of the loop body, made the store part of the loop, and the first run left it after the Width arm. Once `Probe = 0`
was set right before each test, `107355ee` folded them all and its own run of the loop pass moved the store after the
loop again. With `Probe` not constant on every path, the test stays in the final code. A `goto` from the else arm into
the loop (a second entry) kept the store after the Width arm through to the final layout, but the loop's code changed
(15 of 49 blocks paired). VC10 lays the store 7 blocks from the end for all of these, except the two whose `Probe` test
stays in the code. There it puts the store at block 20 or 21, where Steam's 467280 has it (21), with that test still in
the code.
