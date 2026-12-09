# cl 13 has no inline budget in game-sized functions: each call site is scored on its own

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** the original calls an inline's out-of-line copy at some sites of a big function and inlines it at others
(or calls one where this build inlines it), and it looks as if the original ran out of an inlining budget part-way
through, as VC6 does in RenderWare
([2026-11-12-0130](2026-11-12-0130-vc6-inlines-each-level-in-turn-within-a-budget-set-by-the-callers-size.md),
[0735](../decompiling.md#calls-and-inlining-calls)).

**Seen** (measured with `tools/logging-cl.py` and the game's flags on generated files, `src/Game/Maths/Vector.h`'s inlines,
scripts in the agent's `build/rinl/`):
- **No budget below about 68,000 units.** Up to then every site gets the same `early` cost however many sites came before
  it and whatever they inlined: 1000 `MagnitudeSqr` sites in one function all scored 15 until the 546th. The limit is on
  the caller's size in `size68` units (a callee's `size68` is in the same units: a plain float statement is 23, about one
  unit per byte of code). With one site after N such statements, `early` was 15 up to N = 2975 (68,437 units) and 30 from
  N = 3000 (69,012). The size counts the whole function as written, code after the site too, plus every body inlined
  ahead of it in source order: 700 sites went over at the 628th, 1000 at the 546th, and 1500 statements ahead of 700
  sites at the 219th. Over the limit, `early` doubles (15 to 30, `operator-` 17 to 35) and climbs by one every few dozen
  sites, so cheap inlines start going out of line. No game function is that big (the 1000-site `operator-` test went over
  after 41 sites only because each of its statements was already ~60 units), so this is the rule only for the script
  switches at most.
- **Per function, not per unit:** two functions of 700 sites each went over at the same site.
- **`__forceinline` spends it too:** 600 forced sites ahead of plain ones put the plain ones over from the start, though
  the forced ones themselves are never scored (`early=-1`).
- **Declaring makes no difference:** an inline member defined in the class, with `inline` in the class, defined outside
  it with `inline`, defined outside without `inline`, or defined after the caller all scored `cost78=31 early=15`. A
  free function with the same body: `static` scored `early=17`, `inline` with external linkage 22.
- **Nesting:** an inline's inner calls are decided once per inlined copy, in the callee's own context (their `weighted`
  is their `early`, not scaled by where the outer call sits), and the outer callee's cost includes the inner bodies it
  inlined (`Magnitude` 33 with `MagnitudeSqr`'s 31 in it; a wrapper adding `+ 1.0f` to it 43).
- **Earlier inlined code doesn't move later weights:** a site under three nested `if`s scored the same after 20 inlined
  clamps (with their own branches) as after 20 calls, or nothing.
- **What does move a site:** its own block's weight
  ([2026-11-11-1538](../decompiling.md#calls-and-inlining-calls),
  [1540](2026-11-11-1540-a-calls-inline-weight-follows-the-loops-and-branches-ahead-of-it.md)), and its arguments: `g[0]`
  costs 3 less than `g[5]`, a constant float argument less than a variable, an argument that is itself a call 3 more. In
  a `switch` the cases' weights follow how many labels it has: in `CCam::Process_M16_1stPerson` (5105c0) each attach
  direction case's `GetMatrix` scores 190 with five labels and 91 with four, while `default` stays at 52.

**Try:** when one function's sites of the same inline split differently from the original's, don't look for a budget
or for a missing statement far above. Score the sites with the logging compiler: a site the original calls but cl
inlines with `early` under `inlS + 5` (14) is inlined whatever its weight, so its own arguments must cost more in the
original. `CEntity::PreRender` (535fa0) inlined `GetRight() * 0.07f` at `early=11` where the original calls
`operator*(const CVector &, float)` at four sites; reading the camera's matrix through `TheCamera.GetMatrix()` instead of
`TheCamera.m_cameraMatrix` gives `early=14`, the call (weighted 16396), the original's 0x9c frame and every other call,
2487 bytes off to 17. A site over `inlS + 5` turns on its block's weight: the loops and `&&`s ahead of it, the switch's
labels, a flag tested later. Two drafts the "budget" idea was blamed on aren't inlining problems at all: `ProcessSphereTriangle`
(416ba0) makes the same nine out-of-line `operator-`/`Magnitude` decisions as the original and only tail-merges more
of them, and `CTaskComplexKillCriminal::ControlSubTask` (68e950) calls `operator-` out of line at every site, as the
original does.
