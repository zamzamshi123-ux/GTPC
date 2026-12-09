# A late temporary's number is 32 times the pools opened before the late pass plus the late temporaries before it, so a dead block in a big function moves only pools

Family: locals

**Symptom:** a tag keeps a dead block, a dead statement or redundant nested float brackets only for the numbers of
C2's late temporaries (`tvN` in the commute lines): #2730 (UpdateCarOnRails), #2881 (FlyingControl), #2721
(TestSphereTriangle), #2735 (CastShadowEntityXY). A readable stand-in has to give the same numbers, and it isn't clear
which count it has to match.

**Try:** split the number in two. c2b (2026-11-25, no PR; pool hooks on the logging C2, kit
`~/.cache/gtasa-pc/fm/c2b/kit/`, `an.py` reads a log per function) measured, against the same function without the
construct:

`tvN = 32 * P + L`, where P is the pools of 32 opened by any symbol class before the late pass starts, and L the late
temporaries made before the statement. C2 hardly frees its early temporaries before the late pass, so their pools count
the IL nodes of the whole function, wherever they are. The locals class (parameters, named locals, front-end `$T`s,
split members, inlined callees' parameters) opens a pool when its live count passes a multiple of 32, less one. So a
construct moves a late number by 32 for each pool it opens, anywhere, plus its own late temporaries if it comes before
the statement.

| Construct | Early | Locals | Late | `#615` |
|---|---|---|---|---|
| a float bracket pair round arithmetic, or round a whole call argument | +1 | 0 | +1 | +1 |
| each further redundant nested pair `((x))` | +1 | 0 | +1 | +1 |
| an integer bracket pair | 0 | 0 | 0 | 0 |
| a float pair in an unrolled loop's body | +6 | 0 | +20 (main pointer), +40 (remainder) | +5, one per copy |
| a named float local used once | 0 | +1 | +1 | +1 |
| a float getter for a member read | 0 to +1 | +1 | +1 | +1 |
| `bool f = false; if (f) { S }` | S's nodes + 1 | +1 | S's nodes in a small function, 0 in a big one | 0 |
| `const bool f = false; if (f) { S }` / `if (0) { S }` | 0 | +1 / 0 | 0 | 0 |
| `for (i = 0; i < n; i++)` against `if (n > 0) do {} while` | same | same | `for` +8 | `for` +2 |

Inside a dead block plain subexpressions are CSE'd (`g1*g2 + g1*g2` costs one product), but every inline expansion is
fresh: each `FindLinkPointer(CLinkAddress)->Dir.../100` costs about 33 early temporaries and 5 locals, `(a - b).Mag()`
22 and 10. A dead block is gone before scheduling, so it adds no node. A `const` or `if (0)` block adds no symbol and
no temporary, though the reads in it still decide which member is numbered first
([11-25-1407](2026-11-25-1407-a-code-less-tests-spelling-class-decides-which-c2-passes-it-reaches-a-literal-a-known-variable-or-a-threaded-repeat.md)).

With and without each tag (hooked compiles of the real files), what moves is only P at the big functions:

- **#2730**, UpdateCarOnRails: the block's 20 FindLinkPointer terms take the early count from 738 to 1685 and the locals
  from 86 to 127, 30 pools, with the same late count (356). The seed goes from `tv1085` to `tv2045`, +960, and nothing
  else moves. It needs 2 pools fewer (the seed at 1021). Direct timer reads, CoorsX/8 direct, `m_vehicleType` and no
  Result each save a little; all four together open one pool. Naming the two wobble seeds (`Int32 OldWobble =
  RandomSeed + OldLink.GetIndex();` used by DirVec1.x and .y, the same for New) is the first readable form to reach 2
  pools by itself (early 700, -64), but cl can then no longer drop the link's `& 0x3ff` under `& 7` and `>> 3 & 7`, so
  it's 4 bytes off (0x554 against 0x550, from +22f). That lead is closed: the original computes each sum per
  statement, and no naming of a shared seed matches (lds, #4139,
  [11-25-1543](2026-11-25-1543-cl-folds-a-mask-under-a-narrower-consumer-only-within-one-expression-so-a-named-value-with-two-consumers-keeps-it.md)).
- **#2881**, FlyingControl: the dead statement's 9 member products add 33 early temporaries over a slack of 1, so one
  pool, and bDebug one local. It moves vecAirSpeed's y and z (`$3348`/`$3359` to `$3381`/`$3424`) and the plane's
  vecRudderArm.x (`$2352` to `$2385`). tvn's 21 trailing GetMass/GetTurnMass sites open the pool and fix four sites,
  but the rudder arm's x stays `$2352`: a getter's early temporaries come after that member is numbered, the dead
  statement's before. Blocked.
- **#2721**, TestSphereTriangle: the two blocks are +93 early and +57 locals, 5 pools at exact points, about 150
  symbols, two thirds of them inlined calls' locals. Blocked.
- **#2735**, CastShadowEntityXY: the four redundant pairs are 20 paren nodes (4 pairs times 5 unrolled copies), +20
  early (one pool) and +208 late. All four removed is 2076 bytes from +4e; 1 to 3 removed, 1 byte. The plane-z loop or
  the bunch copy loop as a `do`/`while` changes the function's length (6 failed). A single-use named float is one pair
  each, so about 5 would be needed, which is a pad by aud44's test. Blocked.

So in a big function a numbering dead block needs a code-neutral form that adds or removes whole pools of early or
locals symbols, anywhere in the function, and statement-level forms that remove an inline expansion or share a
subexpression change code. One live construct does move the late numbers with no code: an expression written again
that C2 merges adds early temporaries, so it moves every late number by whole pools, never by a residue
([11-25-1543](2026-11-25-1543-an-expression-written-twice-that-c2-merges-adds-early-temporaries-and-leaves-no-code-so-it-moves-every-late-number-by-whole-pools-only.md)).
Before taking a probe for a count, check the pools, the `tv`s and the `$T`s with and without it: #2970's moves no
count but moves the CRect's `$T`s by a pool
([11-25-1543](2026-11-25-1543-printmaps-probe-moves-the-crects-t-numbers-as-its-early-temporary-wins-pool-1024-from-the-locals-so-read-the-t-numbers-before-calling-a-probe-no-numbering.md)).
