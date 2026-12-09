# cl 13's inline verdict is a frequency threshold: a callee of early e stays out of line at a site of frequency f when e is at least 518 / (6 + 1/f)

Family: calls

**Symptom:** a tag keeps an always-true test, a dead branch or a run-once loop only to move a call's inline verdict
(the original calls where ours inlines, or the other way round). Under the 2026-11-24 ruling such steering stays
tagged, and paying it needs a natural form that gives the call the same verdict. The question is which frequency the
site needs and which constructs can give it.

**Try:** work it out from the logging compiler's `early` and the site's frequency before trying forms. The weight is
in [decompiling.md's inliner section](../decompiling.md#cl-13s-inliner-weights). inl2 checked it on 3090 sites from
stw's four logging compiles (`~/.cache/gtasa-pc/fm/inl2/pts.txt`, extractor `kit/pts.py`) and its own
(`fm/inl2/lg/`):

- `weighted = floor(early * (6 + 1/f) / 7)` for f up to 1. Where early is over 13 and f is from 0 to 1, it's within 1
  of the logged value at 571 of 613 sites in pts.txt and 277 of 284 in inl2's logs. The misses are callees with loops,
  which weigh more.
- A callee inlines when `weighted < 74` (inlT; 74 itself stays out of line) or `early <= 13`. That gives every logged
  verdict with a weight (712 of 712, and 338 of 338 in inl2's logs). inlS = 9 and inlT = 74 at every site. At f = 0 a
  call is never inlined.
- So at frequency f, a callee stays out of line when early >= 518 / (6 + 1/f): 37 at f = 1/8, 23.5 at 1/16, 13.6 at
  1/32. Below 1/32, every weighted callee stays out.
- Two checks in inl2's logs (CPed::PositionPedOutOfCollision, 5e0820): `operator-` with early 14 at f = 0.03125
  logs weighted 76 (floor(14 * 38 / 7)), so it stays out. `CPlaceable::GetHeading` with early 19 logs 103 at 0.03125
  and 40 at 0.11328125.

The frequency is the caller's block frequency, worked out once on the raw IL before anything is inlined or folded. A
nested site uses its callee's own frequencies, so it's 1.0 in a straight-line callee.

- `if (1)`, `if (known)`, `&&` and `||` are each a real 50/50 branch. A merge gives the frequency back, so an `if` with
  an empty arm changes nothing after it.
- A switch's range test is 50/50, and then what's left is split equally over the jump table's targets, `default:`
  included.
- In a `for` or `while`, the body runs at 5 times the entry, and so does everything after the loop (the exit leak,
  breaks included).
- In a `do`/`while`, the body runs at 10 times the entry and the exit at 1, so `do { } while (0)` is x10 and two of
  them nested x100.

So only a branch makes a site colder, and only a loop makes it hotter. A verdict is reachable only where the text has
a construct with the right frequency at the right place. inl2's four issues (no PR, as none does):

- #2303, PositionPedOutOfCollision: `operator-` (early 14) needs f <= 0.0323, and its block has 0.1133. But
  GetHeading and SetHeading (early 19) in the bNearestCoors block need f > 0.047. So the cooling must be local to the
  comparison, and only a folded test in the car arm gives that. A `do`/`while` side loop made everything after it 3.6
  times colder: `operator-` went out (76), but so did Get/SetHeading (103), and 6 functions failed.
- #2820, CProjectileInfo::Update (738b20): `GetRandomNumberInRange(0, 100)` (early 43) needs f <= 0.165, one more
  halving than the teargas arm's 0.3125. Even with no argument bonus (early 53) the weight is 69. Only a branch inside
  the teargas arm or above it would do, and the binary has none there.
- #2672, CPedAcquaintanceScanner::AddAcquaintanceEvent (606ba0): the BadlyLit constructor (early 50) needs f > 0.229,
  11 times its 0.0208, or an early of 13 or less. Only a loop could heat it, and there's no natural one.
- #3175, CRoadBlocks::GenerateRoadBlocks (4629e0): this one is the block layout, which is a reverse postorder. The
  batch has to be explored before the store, and the store before init's end, so it needs a branch ahead of the outer
  test whose target reaches the batch. Five new forms (early-outs with `goto`, nested arms, `== 0 || == NULL`) each
  were 904 to 1127 bytes off.

Early comes from the callee's cost78 less the argument bonuses: 5 for a constant argument (an int local that
propagates as a constant counts), 2 for a variable. A float passed through a named local stays a variable
([11-24-0731](2026-11-24-0731-a-float-constant-passed-through-a-named-local-is-a-value-argument-to-cl-13s-inliner-so-it-can-keep-a-call-out-of-line-where-an-always-true-test-did.md)).
inl2's runner and logs are in `~/.cache/gtasa-pc/fm/inl2/` (kit/vv.py, kit/lg.sh, runs/, lg/).

**These frequencies are the inliner's only (cfa, 2026-11-25).** They aren't register weights: a block's colouring
weight is `1 << loop depth`, and no code-less test changes a priority
([11-25-1407](2026-11-25-1407-no-code-less-test-changes-register-priority-a-blocks-colouring-weight-is-1-shifted-by-its-loop-depth-not-the-inliners-frequency.md)).
And every spelling of a code-less test halves the frequency, but they differ in what else they change: a literal
(`if (1)`, a `const`) only the frequency and the locals' numbers, a variable with a known value
(`bool b = true; if (b)`) also the block layout and the late temporaries. So #2820 needs a literal test (a variable
moves the layout, 2479 bytes), and #3175's always-true local is a layout lever, not an inliner one: `if (1)` gives the
no-test bytes there, and `Int32 nOne = 1; if (nOne)` matches
([11-25-1407](2026-11-25-1407-a-code-less-tests-spelling-class-decides-which-c2-passes-it-reaches-a-literal-a-known-variable-or-a-threaded-repeat.md)).
