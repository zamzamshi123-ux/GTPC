# 2026-11-14: solo43, tools/line-diff-fixup.py

**Done**
- Proposed tools/line-diff-fixup.py and tools/line-diff-prelude.h, for the maintainer to review by hand. line-diff.py
  itself is unchanged. The fixup script uses line-diff.py's `analyse`. It writes a prelude and a folded, edited text of
  our file for each function, and loops on clang's errors. Over the 69 functions of solo40's scan that didn't compile in
  Android's file (`--failing` on that run's JSON), 55 compile with it, and 27 with `--decl-only`.
- What it does and why is in the script's docstring. The leads read with it are in
  2026-11-14-1002-solo43-line-diff-preludes-and-leads.md and #2438.

**Decided**
- A separate script rather than changes to line-diff.py. The text edits are layout noise of their own (a cast moves a
  line's columns), so a plain line-diff.py run should stay as it is. Each edited line is listed, so its hunks can be set
  aside.
- PC-only members are mapped to an Android member of the same type, not declared, because a class can't gain members
  after it is defined. A load stays a load, so the rows stay on the line.

**Next**
- The 14 still failing: 5 PC signatures that differ from Android's, 3 private or protected members (would need
  `-fno-access-control` in line-diff's compile), CSkidmarks::RegisterOne's two overloads (line-diff splices ours in place
  of Android's other overload, then hits a redefinition), and two mobile rewrites.
