# VC6 schedules in regions of 81 nodes too: integer instructions a place off are a node count, found with dummy statements

Folded into docs/decompiling.md#vc6s-scheduler on 2026-11-14.

Family: order

**Symptom:** a RenderWare function (VC6, `/G5`) has a long run of x87 statements followed by integer ones (zero
stores, a `switch`'s load, a call's pushes, float copies done with `mov`), and the integer instructions land in the
right kind of place (after an `fsub` or `fmul`, ahead of the `fstp` that waits for it) but one or two x87 statements
later than the original's, or split between two places another way (ours six in one place, the original four and two).
Where the integer statements are written, and what follows them, doesn't move them. `RwMatrixRotateOneMinusCosineSine`
(7f1d00), `CameraSync` (7ee5a0, in the inlined CameraBuildPerspViewMatrix) and `_rwMatrixIdentityError` (7f1590).
It's cl 13's region rule (docs/symptoms/2026-11-13-0353-bracket-pseudo-instructions-*, -0442-the-scheduler-works-in-
regions-*, -0612-a-float-named-for-one-use-*), but VC6's scheduler has no log lines to read the edge from.

**Try:** measure the count instead. What was measured under VC6, each with one compile of many variants and the
instruction stream printed as runs of x87 instructions with the integer ones between:

- The region is 81 nodes from the block's start: in a function of `m->f[k] = a[k] + b[k];` statements with two
  integer stores at the end, the stores are hoisted above the last `fstp` except at 26 and 53 statements, 81
  instructions apart, where they fall just past an edge. Nothing crosses an edge, so the integer run starts at the
  first x87 result after it, wherever the integer statements are written, and up to six fit one place.
- A node is an instruction, or a temporary VC6 folds away later: a bracket round a product, a sum or a read through
  a pointer (`(a * b)`, `(p->x)`), or a float named for one use (`RwReal _x = ...; (o)->x = _x;`). No node: a second
  bracket round the same thing, a bracket round a named float local, a member of a local struct or a float parameter,
  a float-to-float cast of a constant, a double constant, `do { } while (0)`, an empty block. `/Zd`, `/Z7` and `/FAs`
  change nothing.
- To find how many nodes the original has more or fewer, add dummy statements at the top of the block until the
  integer run sits as the original's does: a bare `p->a = p->b + p->c;` is three nodes, a bracketed one four, and
  each count gives another arrangement (in `CameraSync` one to twelve were tried and only eight gives the original's
  `mov; fstp st(0) x3; mov; mov; push 0; mov; mov; mov; push ecx`). `RwMatrixRotateOneMinusCosineSine` wanted four
  more than its three bracketed rows, `CameraSync` eight.
- Then look for the form. With the SDK header's vector macros every operand and product is bracketed already, so
  brackets can't add that many, and Android's DWARF has no more locals: what's left is the macros' own text.
  `RwMatrixRotateOneMinusCosineSine` matches with pointer temporaries in RwV3dScale and all nine rows bracketed, and
  with 133 other mixes (FAKEMATCH #2287: the count is shown, the form isn't); `CameraSync` comes within two bytes
  (one product's operands) with named temporaries for the three products in RwV3dScale and RwV3dIncrementScaled.
  The public header's `( (s))` spacing says its macros were expanded from others, so the SDK's own text for them
  may have had more in it than the header shows. Unconfirmed.

This is what docs/symptoms/2026-11-13-1458-vc6-integer-moves-a-place-early-or-late-* saw without the reason: the
brackets there moved an edge by adding nodes ahead of it, which is why only ones early in the block did anything.

Seen since (t5): the count can sit in a loop body too. `VectorMultPoints` (7ed670, bavector.c) has every x87
instruction of the original, but VC6 hoists the two pointer steps and the count's `dec` into the middle of the body,
where the original has them after the last store. Dummy statements anywhere ahead of the steps put them there with
exactly 12 or 13 nodes more (9-11 and 14 on aren't it), so the original's body has a region edge just before them;
the natural source of those nodes wasn't found. And a count of one or two needn't be scattered brackets:
`_rwMatrixIdentityError` (7f1590) matched with the first statement's whole right-hand side bracketed,
`error_x = (mx->x - ((RwReal)1));`, where the search had found two products of the next statement (#2274). Its y and
z twins compile the same bracketed or not, so writing the three differences alike gives one uniform form.
