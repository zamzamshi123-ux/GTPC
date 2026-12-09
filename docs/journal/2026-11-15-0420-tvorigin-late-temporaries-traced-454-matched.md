# 2026-11-15: every late temporary traced to its pass and node; #454's two PedGeometryAnalyser ties matched (tvorigin)

**Goal:** say which pass and which IL node or source construct makes each C2 late temporary (tvN), and use that on
#454's 5f3880 LiesInsideBoundingBox and 5f3970 IsEntityBlockingTarget, which tie on two late temporaries 164 apart
(#2571).

**How:** in a copy of the pool study's C2.DLL database, `sym_new(kind 15)` has a single call site
(10706f1c). Its callers are the value-numbering table's "new entry" routine (10706dfe, 16 callers) and two
strength-reduction/unroller spots. A hook on the private logging C2 in the worktree's build/logging-cl (restored
afterwards) prints each temporary's number, the IL opcode it stands for, the call chain up to the pass (checked against
the call graph exported from the database) and, in the main walk, the tuple and its line. The kit and the names given
in the database are in `~/.cache/gtasa-pc/ida/tvorigin/` (NOTES.md). The rule is in the symptom file of the same time.

**Checks on tiny cases (kit/t/):**
- ta: `a.x*b.x + a.y*b.y + a.z*b.z` makes 21 temporaries in the main walk (per term, an address add per nonzero
  offset, address entry and load per operand, the multiply, then the sum's adds) plus 2 after it. With `(a.x * b.x)`
  it makes exactly one more, a `paren` entry before the last add.
- tb: #454 in miniature (a radius test, then a loop of `n[i].x*p.x + ... + ds[i] < 0`). `p + 4` is tv166 (2 mod 4)
  and the walking pointer tv257 (1 mod 4), so p.y loads first. A bracket before the loop inserts one entry, so the
  pointer is tv258 and ties, and the normal loads first. A bracket inside the loop inserts 1 in the main walk plus 2 in
  each of the first two unrolled copies, so the pointer is tv260. Each shift is exactly the number of new entries
  before the pointer.
- tc: a cross product whose third line repeats the first's expression makes 3 fewer temporaries (the CSE hits). One
  more early pool moved every tv by 32 there (128 -> 160), and the count didn't change.

**#454:** between tv267 (`vPos + 4`, made by the main walk at FromSubtract) and tv431 (the walking pointer, an unroller
induction expression) 5f3880 has 77 main-walk entries, 16 store entries, 2 + 9 from the two short passes, and the
loop's: two from 1074A876, six from the unroller's induction expressions, and 51 from re-numbering its copies.
5f3970 has the same structure (tv302 -> tv466). In the original, pos.y loads first, so the pointer's number mod 4 has
to be lower than the address's: 5f3880 needs any shift other than 0 mod 4, and 5f3970 needs 2 or 3 mod 4.
libGTASA's columns (with the file's tight products, `a*b`, which line 2184 shows) allow three brackets, each one node
outside the loop:
- 2152:18 `if(f2 < (fRadius*fRadius))`: 5f3880's pointer goes to tv432 (0 mod 4).
- 2184:53/80/88: the bound radius product first and the whole sum in brackets (the "one character short" of #2571).
- 2193:25 `float obscVal = (radius*0.5f);`: with 2184, 5f3970's pointer goes to tv468 (0 mod 4).
- 2200:10 `dot + obscVal` (neutral, as #2571 found) is taken as well.
Both functions match, the FAKEMATCH (#454) forms are gone, and the ColSphere entry of #454 is untouched. The
unbracketed spaced forms (`fRadius * fRadius`, `radius * 0.5f`) fit the columns too, so the brackets rest on the
file's own spacing on line 2184. A bracket round the whole loop sum (`dot = (... + dists[s]);`, which also fits the
columns) matches as well (+6), but isn't needed.

**Checks:** build.py ends in `matches`, try-func --all 0 failed, build.py --nonmatching builds, and check-relocation
shows only the 9 known Radar bytes (585fac/587fd9/587ffa).
