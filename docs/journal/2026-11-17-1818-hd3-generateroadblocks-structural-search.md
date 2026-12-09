# 2026-11-17: hd3, GenerateRoadBlocks (4629e0): a structural search over the source (notes only)

**Done:** for `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54), ran a search over source forms instead of trying
them by hand.
- **Evaluator** (`ev.py`): compiles the whole unit with one variant of the function twice in parallel, using the stock
  cl 13 and the NOLAYOUT C2 copy (rb1's recipe, the late pass nopped). It takes about 2.2 s. From the final object it
  runs cfg.py's walk against the compact exe: pairing (48 of 49, the paired loop's pad aside), identical bodies with
  relocated fields masked, and blocks out of the original's order (n - LIS). From the NOLAYOUT object it prints the
  pre-layout order, each block tagged with the original block whose body it has (`J>n` for a jump-only block to n),
  and what follows the Width arm. The test is whether that is a jump-only block to the store (19) or the store.
- **Permuter** (`gen.py`, `search.py`): the function as 15 knobs, one per mutation class.
  - The outer test in 17 forms: `&&`/else, `!a || !b`, `!(a && b)`, nested with the store twice, an else-if chain, a
    bool temp, `do { } while (0)` with `break` either way, `goto` to the else arm or past it, `for (;;)`/`while` used
    once, a `switch`, the script block duplicated into both arms or behind an early `return`.
  - The order of the init statements.
  - The loop as for, while, for(;;)-break, goto, or with a do-while(0) body.
  - Nesting, `continue` or an inverted if/else at the region, DiffX, DiffY, distance, InOrOut, random and node-info
    tests.
  - The Width test in six forms (inverted, ending in `continue`, `!= 0`, inside a do-while(0)).
  - The paired search left by `break` or a flag.
  - The script block in seven forms: early `return`, inverted, Android's inline distance, the index at the top, a
    `__forceinline` helper with or without the early return.
  - Bool temps for two tests.
  - Three invented edges off the Width arm: two float `Pick` gotos and an `if (!bGenerateDynamicRoadBlocks) goto`.

  The search ran in three stages, every one-knob change, then the full outer x Width x loop grid (510), then an
  18-minute beam whose pool keeps one variant per distinct pre-layout order. Each stage stayed under 20 minutes, with
  5 compiles at a time. Every variant's knobs, verdict and order signature were logged (JSON lines).
- 2074 distinct texts, none failing to compile.

**Learned:**
- 381 variants kept the original's final CFG and bodies, and all 381 had the draft's pre-layout order. The only
  other order (111 of them) came from the script block's distance test inverted, which moves only that block's own
  pieces. So no spelling the front end maps to the same CFG and branch senses reaches the ordering differently
  (docs/symptoms/2026-11-17-1818-*).
- None put a block reached from the outer tests after the Width arm. The 35 with a jump-only block there all kept the
  invented `if (!bGenerateDynamicRoadBlocks) goto` test (CFG different). The two float `Pick` gotos fold before the
  ordering: same CFG, same order.
- The closest variants with a different CFG differ only in one body (Android's inline distance in the script block,
  5 blocks out of order as now). The flag exit of the paired search reaches 1 block out of order, but its CFG is not
  the original's (15 of 49 paired).
- Reasoned from the reverse postorder (target first): for the store to land right after the Width arm with the final
  CFG, nothing may finish between the store and the Width arm's discovery. But the region test's `je` to the
  increment finishes the increment first. That agrees with rb1: the original needs code at the ordering that is gone
  in the final CFG.

**Decided:** notes only, nothing kept in the code. The permuter is not in the repo. It is committed in its own git
repository under the scratchpad (`hd3/permuter`: ev.py, gen.py, search.py, summary.py, with hd2's cfg.py and pe.py),
with the logs beside it (`hd3/logs-*.jsonl`).

**Next:** source-level search over these classes is exhausted. What's left is code that changes the CFG at the
ordering and vanishes later: a test threaded by `retarget known`, or a copy merged by cross-jumping. Each needs the
loop pass's placement of a block leaving the loop worked out first (rb2).
