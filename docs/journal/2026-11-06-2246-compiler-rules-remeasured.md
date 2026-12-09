# 2026-11-06: Compiler rules, re-measured here

**Done:** added 33 compiler rules to `docs/symptoms/`, all stamped `2026-11-06-2246`: frame slots, registers, tail merging and
exits, inlining, local numbering, switches, floats and EH states. Each was seen on 13.00.9466 with a small generic test at
`/O2 /Gy /GX /MT`, and the examples in them are what was compiled, some shortened or with simpler names.

These rules were first written down by zsrv's project (`gta-sa-decomp`, `docs/matching_techniques.md`) and were re-measured
here. The project's owner approved reading that one document, for how the compiler behaves only. No game code, name, address
or layout came from it, and nothing from gta-reversed or reVC. The source rule stands for everything else.

**Learned:** of 40 rules tested, 20 held as written and 15 came out different, and those files say what was measured
instead. Four didn't reproduce and aren't in the docs: the order of the arms of a search loop picking a register, temporaries
rotating through a callee-saved register, what happens when nothing falls into a join, and a sum of squares changing term order
between one expression and separate statements. For one, that a copy moves a local's references to its source, the test
couldn't tell.

The corrections that matter most for matching:

- Inlining goes by nesting, but the cost isn't a fixed amount per call: `v();` reaches 15 at the top of a function and `u(g);` 6.
- A local only shifts the scratch registers if it survives. A once-used one gives the same bytes as no local.
- The static that keeps the stack in a cycle goes by which of the three definitions is last, and it's the last one itself.
- A hoisted store and one written ahead of the `if` are the same bytes, but only the first counts twice for slots.

**Decided:** a rule from elsewhere is a guess until it's seen here. Examples are inline code and not fenced blocks, as
`tools/foldsymptoms.py` folds a paragraph onto one table row.

**Next:** only the rules on registers, frames, flow, inlining, numbering and switches, and some of the float and EH ones, were
gone through. More of the same document could be measured the same way, with the owner's say-so.
