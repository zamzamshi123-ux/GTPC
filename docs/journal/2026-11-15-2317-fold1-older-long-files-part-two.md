# 2026-11-15: fold1, the rest of 2026-11-07 to 2026-11-12's long files folded by hand

**Done:** the other 63 long write-ups of 2026-11-07 to 2026-11-12 folded into decompiling.md as short points linking
their files, which keep a `Folded into` line. With #2724 this folds every symptom file that was on main when fold1
started; only the three that other agents added since (2026-11-15-2241, 2254, 2259) are left, for the next fold.

- **The logging compiler's sections**: what orders a commutative x87 op's operands as first measured from outside
  (12-1732, whose own correction points at the numbering), cl 13's lack of an inline budget in game-sized functions,
  scoring every site of a written-out inline, `while`s compounding weights, helpers in another file, a class parameter
  with a destructor; VC6's inliner as first measured (one level at a time, bigger helpers, `__forceinline` spending the
  budget, result locals, the dword compare helper, dropped statics); more cl 13 allocator forms; the 2D-distance budget
  in the x87 stack; arms after the epilogue, tails copied per arm, `||` early returns and switches with no `default`.
- **Compiler**: what cl 13 needed that VC6 doesn't, the "9044 compiler" notes that were VC6, and the VC6 forms that
  matched RenderWare drafts; `/J`'s ten XUTILITY symbols.
- **Statements, inline copies, EH, CVector, static initialisers, hand-written assembly**: addressing as names, CRect
  temporaries and HUD macros, matrix rows member by member, named float constants, `?:` against if/return inlines,
  getter widths, retrying tags; how unreferenced copies were placed; FuncInfos counting folded `new`s; the
  bracketed Magnitude before form A; the `_$E` keys' history; the HASP dongle library at 401000.

**Learned:** most of these days' long files are the first, outside measurements of rules the logging compiler later
read exactly (operand order, the round robin, the allocator's weights). Folded as pointers to the rule rather than as
rules of their own, they don't contradict it: 12-1732 already says, in its own last paragraph, which of its counts are
the pools and hashes.

**Next:** the link pass: links in the tables, journals and symptom files to files the tool folded and deleted.
