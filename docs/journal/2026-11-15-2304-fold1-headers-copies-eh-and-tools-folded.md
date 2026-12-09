# 2026-11-15: fold1, the header, inline-copy, exception-handling and tool readings folded by hand

**Done:** 30 long write-ups of 2026-11-13 to 2026-11-15 folded into decompiling.md, each keeping a `Folded into` line,
and one marked `Superseded by`. With this, every 2026-11-13 to 2026-11-15 file that was on main when fold1 started is
folded, but for those in open PRs.

- **CMaths::Min and Max** (2): Maths.h's DWARF layout and the ternary-era workarounds that went.
- New **CVector and CPlaceable** (6): how Vector.h's form A (#2473) was reached, what it flipped and what fixed it, and
  `GetPosition` as an if/return after the class.
- **Inline copies and function order** (6): unreferenced stubs are never vtable entries, dead locals and unused file
  statics emit constructor copies (and move guard names), implicit constructors of defined arrays, a destructor after
  a file's last function, copies whose user was a draft.
- **Exception handling** (1): state numbers, stores, funclet order and placement `new`.
- **Compiler**, **Closing a near miss**, **Where the rewritten forms come from** (5): VC6's byte narrowing, SDK label
  numbers, cl 13's `f`-suffix macro parameter, rank-drafts' counts, SecuROM's reassembly rules.
- **Reads, arguments and copies**, **Floats**, **Operand order** (10): signed casts on sums, a zero written first, VC6's
  compound nibble stores and named float locals, float homes per arm, constants moved last, temporaries a local can't
  separate, a reference local's `this`, and a C library `floor` a pool of temporaries short.

**Decided:** 2026-11-13-0008 ("what only a named local gives": take the local as the original's) is marked superseded
by 2026-11-14-0434, as solo42 had found: without a DWARF local the asm alone isn't evidence for one, which the debug-info
section already says, so the old advice isn't repeated.

**Next:** the 2026-11-07 to 2026-11-12 long files, then the link pass.
