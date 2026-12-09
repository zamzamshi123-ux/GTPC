# A Magnitude2D keeps y on the x87 stack or pops it by how much CVector work the whole function has

Folded into docs/decompiling.md#the-x87-stack on 2026-11-15.

Family: floats

**Symptom:** `(CVector(...) - Center).Magnitude2D()`, with the difference's x spilled to its temporary and y on the
x87 stack, comes out in one of two forms. The original's, in source order, keeps y until after the root:
`fld [x]; fmul [x]; fld st(1); fmul st(2); faddp; fsqrt; fstp st(1)`. The other squares y first and pops it:
`fld st(0); fmulp st(1); fld [x]; fmul [x]; faddp; fsqrt`, 4 bytes shorter. In `CTrain::DoTrainGenerationAndRemoval`
(6f7900, #284) the main track's loop and the SF block's first distance have the first form, as in the original, and
the SF block's loop has the second, 76 bytes off with the short `jnp` it makes.

**Seen:** in a scratch copy of train.cpp compiled with the logging cl, giving each fsqrt site K (keeps y) or P (pops
it first), the draft gives `mmPPmKKP` and the original is `mmPPmKKK`:

- One more CVector temporary anywhere in the function turns the next K into a P, in a fixed order: the SF loop first,
  then the SF block's first distance, then the main loop. `if (false) { CVector V; V = CVector(1.0f, 2.0f, 3.0f); }` at
  the top of the function or at its very end gives `mmPPmKPP`, three of them `mmPPmPPP`. Two dead `Center = Center -
  Center;` or `Center = CVector(...)` do the same; one dead `Dist = CVector(...).Magnitude2D()` doesn't, two do; dead
  `Dist = Center.Magnitude2D()` or `CMaths::Sqrt` calls (no temporary) do nothing.
- One less turns the P back: replacing the station loop's or the train loop's distance with `0.0f` gives `mPPmKKK`,
  the original's form at the SF loop (those changes are code changes, so only a probe).
- It isn't symbol numbers: 1 to 48 `extern` declarations ahead of the function, 1 to 32 dead block-scope locals just
  ahead of the SF loop and the sites' temporaries' numbers mod 64 change nothing. Inlining doesn't move either: every
  call is inlined in all of these.
- Code-neutral rewrites that drop a temporary or a local didn't do it: one function-scope `Center` for both cases, no
  second `Center`, the `CVector(0, 0, 0)` argument or the `CVector(2222, -1750, 0)` operand from a global, the station
  and train loops' own `Dist` locals merged into the outer one, `GetCoors()` at any one or two of the three loop sites,
  and `Magnitude2D` written as `Sqrt((x * x + y * y))`, `Sqrt(Magnitude2DSqr())` or with each square bracketed.

**Try:** when one site of a repeated inline gets the short form and its twins don't, the function has more of what the
optimiser counts here than the original did. Look for a temporary the original wouldn't have made (a by-value copy, a
`CVector(...)` operand, an extra named vector) that leaves the code the same, and probe with `if (false)` temporaries
to see which direction the count has to move.
