# A float constant passed through a named local is a value argument to cl 13's inliner, so it can keep a call out of line where an always-true test did

Family: calls

**Symptom:** a function matches only with an always-true test (`else if (x != Y)` that can't fail there, an `if (1)`,
a run-once loop) around a call to a header inline. The test does nothing but make the call's block colder, so the
inliner's weighted cost rises above its limit and the call stays out of line. Under the maintainer's 2026-11-24
"Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)) a test that only steers the compiler stays
tagged, so it's debt to pay off.

**Try:** raise the call's own cost instead, with a float constant argument passed through a named local. cl 13
doesn't fold a float local into a constant before the inliner runs. So the argument counts as a value (a bonus of 2)
and not as a constant (5), and the call site's `early` goes up by 3
([decompiling.md](../decompiling.md#cl-13s-inliner-weights) has the bonuses and the weight formula). An `int` local
does nothing: cl propagates it as a constant first.

`CPlayerPed::ProcessControl` (60ea90) had #1208's `else if (GetMoveState() != PEDMOVE_SPRINT)` in the move-state
switch's default arm, after `if (GetMoveState() == PEDMOVE_RUN || GetMoveState() == PEDMOVE_SPRINT)`, so the test can't
fail. stw (#4064) made it a plain `else` and passed `float fRecoverRate = 1.0f;` to both `HandleSprintEnergy(false,
...)` calls, the default's and NONE's. stw's logging compile shows the default's call going from early=22, weighted=72
to early=25, weighted=78 (PlayerPed.cpp:2661-2678). That's above inlT=74 at the plain `else`'s frequency, so the call
stays out of line and still merges with NONE's call, as in the original. The bytes are the same.

**What one argument can't pay.** stw measured six more steering tags and left them:

- #2303 `CPed::PositionPedOutOfCollision`: the tests keep `operator-` out of line (early=14, weighted=82). Without them
  the block is 4 times hotter and the weight about 30, and `operator-`'s cost78 of 37 leaves no argument that could
  make that up. It needs a natural block structure that's 4 times colder.
- #2820 `CProjectileInfo::Update`'s `if (1)`: `GetRandomNumberInRange(0, 100)` has early=43 (cost78 54, less 1, less
  5 for each constant). It weighs 76 with the `if (1)` and about 56 without. Both arguments as values give 49, which
  would still need a frequency of 0.22 against 0.31.
- #2672 `CPedAcquaintanceScanner::AddAcquaintanceEvent`: BadlyLit's constructor (early=50) is weighed under 74 only at
  the two run-once loops' x100 frequency.
- #2356, #3175, #2686 and #2726 aren't inliner tags: one `lea` operand order, a block layout, a cross-jumped tail and a
  `goto`'s spellings, each measured with every readable form stw tried.

stw's kit is `~/.cache/gtasa-pc/fm/stw/kit/` (`lg.sh` is a logging cl 13 compile with the build's flags), and the
numbers for each tag are in `fm/stw-result.txt`.
