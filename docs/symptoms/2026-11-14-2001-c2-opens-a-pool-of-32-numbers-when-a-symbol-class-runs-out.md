# C2 opens a pool of 32 numbers when one of its five symbol classes runs out, and every later number moves by 32

Folded into docs/decompiling.md#operand-order on 2026-11-15.

Family: order

**Symptom:** the `tv` or `$` numbers that rank a sum's terms (decompiling.md#operand-order) are 32 too few or too many,
and counting probes move them in steps of 32: nothing for 1 node, all at once for 2, or exactly 32 unused locals.

**What C2 does** (cl 13.00.9466's C2.DLL, read in IDA and confirmed with hooks on the logging compiler):

- For each function C2 numbers its symbols from one counter, starting at 0, in pools of 32 consecutive numbers. It
  sorts each symbol into one of five classes, and each class has a pool of its own that it fills in order. The
  classes are C2's own temporaries (the early passes' `tv`s); the locals class (parameters, named locals, the front
  end's `$T`s, the members of any of them that C2 splits, and the parameters and locals of every inlined call);
  globals and statics; a small class this code doesn't use; and the late temporaries made just before the commute
  pass that decides the code, which are the `tv`s that pass prints.
- Each function starts with four pools, numbered in this order: locals 0-31 (C2 itself takes 0, so the function has
  31), globals 32-63, temporaries 64-95, the small class 96-127. The late class has no pool until its first symbol.
- A symbol comes from its class's free list if there is one (the last one freed, which keeps its number), otherwise
  from the class's pool. **When that pool is full, the class opens a new pool, which takes the next 32 numbers of
  the shared counter.** That's the only thing that opens a pool. Temporaries freed go back to the temporaries' list
  (the late ones too); anything else freed goes to the locals' list.
- So a symbol's number is 32 times the number of pools opened before its own, of any class, plus its place in that
  pool. One more pool opened anywhere ahead of it moves it by exactly 32. A count that doesn't push some class past a
  multiple of 32 moves nothing in the pools after it.
- What pushes a class over: the early passes make about one temporary per IL node for the whole function and free
  hardly any before the late pass, so their pools count the nodes of the *whole* function. That's why a node after
  the sum can still move its late `tv`s (#2421's "second pass"). The locals class counts declarations and front-end
  temporaries (split vectors count once per member), plus each inline call's parameters while it's being inlined.
  Locals 0-31 is why a 32nd local "goes to the next pool" (#2054, 2026-11-13-1012).
- How close a class is to its next pool decides what a probe does. *Slack* is how many more symbols can be live at
  the class's fullest moment before it opens another pool. *Deficit* is how many fewer it would take to drop its
  last pool. Measured with hooks on C2's allocator (helpers in the IDA kit: `/home/owner/.cache/gtasa-pc/ida/pool/`),
  with a compile cut after the function.

**Seen:**

- 3 parameters, N unused `int`s, two named floats: with N = 27 the locals class holds 30 + `a`, `b` opens pool 128 and
  every late `tv` moves +32 (tv160 to tv192). N = 60 gives +64. A getter call in place of a member read costs about 5
  temporaries and one local (its `this`). Its return bracketed or not makes no difference: tv164/228/253 both ways,
  both crossing into pool 128 when the temporaries had 3 free. So "an unbracketed float getter opens a pool"
  (2026-11-14-0716) is this boundary, not a property of the return.
- `CTrain::ProcessControl` (6f86a0) under the if/return `GetPosition` (getpos2's branch): the bend's dot product and the
  end's Magnitude rank split members numbered in a locals pool that opens during inlining (2016). At that moment the
  temporaries' pool has 1 free number. One float bracket anywhere in the function moves nothing, two give that pool
  2048 and the members 2078/2079 and 2052 (main's numbers, both sums in the original's order), three open a further
  pool. The two natural nodes are the static-frame test's `(m_vecAverageMoveSpeed.MagnitudeSqr()) <=` and
  `(m_vecAverageTurnSpeed.MagnitudeSqr()) <=`: CAutomobile's and CBike's tests are written that way (2026-11-14-1327),
  and libGTASA's row 1428 has the multiply at column 77, which only the bracket gives. try-func: 6f86a0 matches with
  them under the if/return GetPosition, and on main.
- `CCarCtrl::UpdateCarOnRails` (436540): the wobble's late `tv`s start at 928. 23 extra pools of temporaries come before
  them (the last holds 2) and 2 extra locals pools (the inliner's parameters, 10 free at their fullest). One
  `SetMoveSpeed(CVector(0, 0, 0))` statement is more than 2 temporaries, so it's one pool, and two timer reads are 2.
  Two fewer pools needs 34 fewer early temporaries, or 2 of those and 22 fewer locals-class symbols at their peak.

**Try:** count in pools before counting nodes. From the decisive symbol's number, work out which pool it's in and which
pools open before it. Then get each class's slack at the moment that pool opens. A class with slack s needs s + 1 more
live symbols to open one more pool ahead of it, anywhere in the function for the early temporaries. Look for that many
natural nodes (brackets the columns or sibling code show, a getter for a member read, a named local the DWARF has). A
class with deficit d needs d fewer. A probe count of unused locals that matches only at exactly 32 is one locals pool.
Node probes that match from a small count on, across a run of about 32, are a temporaries pool with that slack.
