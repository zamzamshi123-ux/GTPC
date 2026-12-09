# No code-less test changes register priority: a block's colouring weight is 1 shifted by its loop depth, not the inliner's frequency

Family: locals

**Symptom:** a function's registers differ from the original's, and an always-true test or a dead flag block looks
like a way to cool or heat a block for the register allocator, since the same tests are known to halve a block's
frequency for the inliner (each `if`, `&&` or `||` is 50/50 there,
[11-24-1445](2026-11-24-1445-cl-13s-inline-verdict-is-a-frequency-threshold-a-callee-of-early-e-stays-out-of-line-at-a-site-of-frequency-f-when-e-is-at-least-518-over-6-plus-1-over-f.md)).

**Try:** don't. The two are different numbers. The inliner's frequency is a raw-IL block frequency (an `if` 0.5 to
each arm and back to 1 after the join, a `for` body and what follows it x5, a `do`/`while` body x10, a switch by its
lowering), used only for the inline verdict. A colouring priority uses the block weight `1 << loop depth`
([the register allocator](../decompiling.md#the-register-allocator),
[11-14-1113](2026-11-14-1113-a-register-priority-is-block-weight-times-ranges-in-the-block-times-cost.md)), and a
code-less test's blocks are gone before colouring whatever its class
([11-25-1407](2026-11-25-1407-a-code-less-tests-spelling-class-decides-which-c2-passes-it-reaches-a-literal-a-known-variable-or-a-threaded-repeat.md)).
cfa checked it (2026-11-25, `~/.cache/gtasa-pc/fm/cfa/t/l4.cpp`, a loop with three ranges): the `node` lines' `prio`,
`order` and `weight` and the code are identical with no test, `if (1)`, `bool b = true; if (b)`, a dead
`bool d = false; if (d) {...}` ahead, `if (0) {...}` ahead, and class V with an `else` arm.

A code-less test reaches the allocator only through code it moved: a reordered block list (class V), or a different
inline verdict (any class), which changes what's in the blocks. So when a probe changes registers, look for which of
those it did, in the `order regs` and `caller` lines, before reading it as a priority lever. A priority tie that needs
one more range in a block still needs a range that carries code
([11-14-1202](2026-11-14-1202-a-codeless-local-adds-no-range-to-a-blocks-n-and-a-loop-guard-follows-the-constants-register.md)).
