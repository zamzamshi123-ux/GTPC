# cl 13 scores no callee over about 450, and `inline` changes nothing at /O2

Family: calls

**Symptom:** the original expands a big function where ours calls it, and the logging compiler's line for the call
has `early=-1 weighted=-1` with `go=0` (turned down before scoring); or a FAKEMATCH adds `inline`, `static` or a
definition move to change a verdict.

**Why** (crE, scratch callees under the game's `/O2 /Gy /GX /MT /J`, read from the logging compiler's lines):

- **The cap.** A callee of N statements `g[k] = h[k] * a;` is scored up to `cost78=460` (`early=447`) and refused
  from `cost78=465`. The cap is the same with `inline`, `static`, `static inline` or no keyword, defined before or after
  the caller, with 200 more statements in the caller, at a site frequency of 25 or of 0.125, and under `/d2inlT500` or
  `/d2inlS100`: a fixed constant. It's applied after the constant-argument bonus: a 532-unit callee whose
  `if (b == 0) { 34 statements }` the constant argument `1` removes is scored at `early=-15` and inlined, and refused
  when called with `0`. A static's call-count discount (below) is not applied first: a 601-unit static with one caller
  is refused. Above the cap only `__forceinline` expands (or the body written out); and as `weighted` never falls under
  `early * 2/3`, no callee over about `early=111` inlines by weight even in the hottest block. So
  `CPopulation::PlaceCouple` (cost78 1190, #2536) can't be inlined by any call-site shape, keyword, linkage or order.
- **Keywords.** The same body as a member defined in the class, `inline` after the class, no keyword, or a `const`
  member: `cost78=36 early=21` each (a member's `early` is `cost78 - 15`, a free function's `- 13`). `/O2` implies
  `/Ob2`, which scores every visible function; only `/Ob1` limits it to inline-marked ones (t/o1: a keyword-less callee
  inlines only under `/Ob2`). The game is never built with `/Ob1`, so an `inline` keyword never changes a call site's
  code in a game file, only whether an unused body is emitted.
- **`static`.** A static callee's `early` falls with how few call sites it has in the unit, while `weighted` still uses
  its full cost: cost 29 gives `early` 5, 12, 14, 15 with 1, 2, 3, 5 callers; cost 194 gives 60, 136, 151, 163, with
  `weighted=181` throughout. So `static` moves a verdict only through `early < 14`, for a small callee with one or
  two callers.
- **The callee's cost is its code after its own inlining**: a callee calling a 3-statement helper twice costs 31 with
  the helper out of line and 59 with it expanded (`size68`, the front end's count, stays 33).
- **Depth gives the same `early=-1`.** A chain of 20 small functions each calling the next: the expansions nest, and
  one past the default depth is refused before scoring (`go=0 early=-1` at `cost78=22`). `#pragma inline_depth(16)`
  removes every such line and `#pragma inline_depth(4)` adds ten, so a small callee logged `early=-1` is a depth
  refusal, a big one the cap.
- **Refused with no line at all**: a `try`/`catch` in the callee, varargs. Scored as usual: a static local, a taken
  address, a local with a destructor, `__asm`, a string literal, recursion, a struct or a class with a constructor by
  value, a goto loop, a switch.

**Try:** for a big callee the original expands, don't look for a call-site lever: check its `cost78` against the cap
and the `early * 2/3` floor first; if it's past them the original had `__forceinline` or the body in place. Don't add
or remove `inline` to move a verdict in a game file: it can't. A static helper with one caller is the one linkage form
that moves `early`.
