# 2026-11-15: 738b20's teargas arm, one level deeper (tg738)

**Done:** `CProjectileInfo::Update` (738b20) 22 -> 18 masked (`tools/rank-drafts.py`), 2818 -> 2756 bytes off, size
3395 -> 3369 against 3379. Still a draft. The teargas arm's body is in `if (1) { ... }`, and
`CGeneral::GetRandomNumberInRange(0, 100)` is now called, as in the original.

**The lead (#2645):** libGTASA's rows put the teargas arm's time test, random test and SetPedsChoking (847, 849, 850)
one character deeper than Android's text, and lines 840-846 have no rows.

**What the rows say.** I compiled four texts with r15c the way line-diff does (`line-diff-fixup.py` prelude, then
`line-diff.py --text`): a bare `{ }` round the arm's body, `if (1) { }` round it, and each of those round only the time
test. All four put 847/849/850 at libGTASA's columns (10, 11, 8), and none gives the new line a row. So the rows fit an
extra level, but they can't tell a block from a constant `if`. The line numbers fit both too: `if (1)` and `{` on
841-842, fx..fz on 843-845 (the DWARF's lines), and three closing braces on 851-853 before the rocket test at 854.

There's also a reason to doubt the level. The same "+1 character" is on the rocket arm's lines (857-882) and on the
satchel test (892, 894). Between the expiry test (890) and the satchel test (892) there's room only for a `{`, so there
the extra character has to be whitespace. It may be whitespace in the teargas arm as well.

**What cl 13 says (logging compiler):** GetRandomNumberInRange(0, 100) has early 43 and weighted 56, and inlT is 74.
- With a bare block it stays at 56 and the call stays inline.
- With any `if` level it goes to 76 and the call goes out of line. That holds for `if (1)` or `if (true)`, round the
  whole body or only the time test. The block frequency halves from 0.3125 to 0.156, as #2452's model says.

All the `if` forms give the same 18 masked. The `if` comes from the asm's call, not from the rows, so if 738b20 ever
matches with it, it's a FAKEMATCH.

**Side effects:** the new scope renumbers the function's block statics, so the A/D alias rows go from `?HA` to `?HD`.

**Left (18):**
- the loop's top: i * 9 is scaled in both addresses, and i is in eax;
- moveVec's Magnitude: the original stores x*x with fstp and reloads it after y*y, where ours keeps it with fst;
- i's register at the loop's end;
- two alignment pads (ours is 10 bytes short).

Also seen on 847: the member's column is one later than Android's text puts it, while the `-` is at the same column
(`> (pProjInfo->m_fTimeExpires-17500)` would fit). It's an integer compare, and I didn't try it.

Scratch: `build/tg/` in the worktree (mk.py writes the variants, vr.sh runs line-diff and the logging compile on each).
