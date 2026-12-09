# A switch with four or more targets takes a direct table, a byte-indexed table or a compare tree by its span

Family: flow

**Symptom:** the original dispatches a switch through `jmp [eax*4 + table]` where ours compares, or through a byte
map first (`movzx eax, byte [eax + map]; jmp [eax*4 + table]`) where ours indexes the table directly, or the reverse.

**Try:** count the targets and the span (largest case minus smallest, plus 1). Measured on 13.00.9466 at the build's
flags with `case v: gN(); break;` switches on an int (crD, kit ~/.cache/gtasa-pc/research/crD/gen.py, gen2.py,
cls2.py). Cases that share the default's body are dropped first, and so are values whose case label sits on the default's
body. A case with a body of its own still counts, even one identical to the default's. Below 4 targets cl writes a
compare chain or a subtraction chain
([11-14-1103](2026-11-14-1103-cl13-lowers-a-small-switch-as-a-sub-chain-only-when-a-delta-is-1-or-2.md)). From 4:
- A direct table when it's small. With 4 targets it's direct up to a span of 9 and byte-indexed from 10. With 5 it's
  direct up to 10 and byte-indexed from 12. With 8 it's direct up to 12 and byte-indexed from 16. That fits "direct when
  3 x span <= 4 x targets + about 12", i.e. when the dword table is no bigger than the byte map and the shorter dword
  table plus the `movzx`.
- A byte-indexed table up to a span of 255. With 4, 6 or 8 targets, a span of 200 still gets one and 256 doesn't.
- Past that, a binary compare tree (`cmp eax, pivot; jg; je`). Each leaf of up to 3 values is again a compare or
  subtraction chain (626ac0: `sub eax, 0xca; je; dec eax; je; sub eax, 0x29`), and a dense run inside the tree gets a
  table of its own (`100..104` plus `399` with 6 targets: a tree, then a direct table).

The order the cases are written in doesn't change any of this, only where the case blocks go.

The operand's type or a cast of it, the default (absent, empty, first or last), returns or breaks in the cases,
fallthrough and the function's size don't change any of this either, and every lowering tests the values in ascending
order ahead of the case bodies
([11-21-0448](2026-11-21-0448-a-switch-compares-in-ascending-order-before-any-case-body-so-an-interleaved-or-unsorted-chain-is-an-if-chain.md)).
