# 2026-11-15: fold1, the first half of 2026-11-07 to 2026-11-12's long files folded by hand

**Done:** 55 of the long write-ups of 2026-11-07 to 2026-11-12 (too long or with code blocks for a table row) folded
into decompiling.md as short points linking their files, which keep a `Folded into` line.

- **Count-fragile functions** (11): the first readings of 2026-11-12 the current rules grew out of (C2's constant
  temporaries' order, string literals as the critical symbol, two-symbol windows, the first gHandShaker and PedGroup
  maps), the valued-locals threshold in steps of 32, and the first header flips (4c27d4, train.cpp, 5bd830's reloads,
  5f8180's one-value window).
- **Statements the asm shows** (27): returns, switches and conditions read off functions that matched; float forms
  (arms written out, fallbacks set again, product chains as compound statements, clamps as two statements, brackets
  that reschedule); loops (`CMatrix::Scale`, a search's `break`, member-by-member offsets); PC's own constants and the
  header-constant blocks' placement in `.rdata` and `.bss`.
- **Inliner weights, operand order, the frame, callee-saved saves, non-matching builds, the block layout** (17): the
  older measurements those sections' rules explain now, each pointing at the rule.

**Decided:** where an old file is an outside measurement of something a later reading explains (the commutative load
order "following accesses before the first use", the valued-locals count), the point says so and links the rule
rather than restating the measurement as a rule of its own. The inline-copy and exception-handling files of these days
wait for #2722, which edits the same paragraphs.

**Next:** the rest of 2026-11-07 to 2026-11-12's long files, then the link pass.
