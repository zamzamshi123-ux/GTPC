# VC6: a static referred to once is always offered, and one referred to twice only under 175

Family: calls

**Symptom:** a RenderWare helper is `static __inline` (or `__forceinline`) only so that VC6 expands it, the SDK object
has no copy of it, and nothing shows the original marked it.

**What VC6 offers its inliner** (`/O2 /G5 /Ob2`, measured with `tools/logging-cl.py --vc6` on test files):

- A `static` function the file refers to **once** is offered at that call whatever its size (250 nodes: `caller` line,
  expanded). "Once" counts references, not callers: the same static called twice from one function, called twice from
  another static, or with its address also taken is a function with more than one reference.
- A function referred to more than once, `static` or not, is offered only under 175 nodes (166 offered at both calls;
  250 has no `caller` line at all, and isn't counted in `left`).
- `__inline` (or `__forceinline`) is offered whatever its size and however often it's referred to.
- Where it's defined doesn't matter: a static defined after its caller, with a prototype above, is offered the same.
- A static whose every reference was expanded has no copy in the object (so the SDK object can't show it either way).
  One refused anywhere keeps its copy, as d3d9device.c's D3D9ClearCacheShaders/D3D9ClearCacheMatrix in the SDK object.

So `__inline` is needed only for a function of 175 or more referred to more than once; a helper with one call site is
expanded as a plain `static` exactly as it was with `__inline` (the budget rules, docs/decompiling.md#vc6s-inliner,
don't look at the keyword). Only `__forceinline` changes the budget: it's free.

**Try:** drop the `__inline` from a one-call helper and check the whole file with try-func. For a start shared by two
callers that needs `__inline` at its size, split it into plain statics under 175 and solve the budget: each one over 40
is charged its size, 40 or less is free, and each call statement adds 4 to the caller (8 to its budget).

Seen in:
- d3d9convrt.c's palette helper of _rwD3D9ImageFindFormat (7ffff0) and d3d9dxttex.c's two DXT1 helpers (81e720): plain
  statics, same bytes (#2547).
- _rwD3D9RenderStateOpen/Reset (7fcac0, 7fd100, #2167): their 237-node shared start had to be one `__inline`. Split per
  cache, as d3d9device.c clears its own, the four plain statics are 97, 97, 21 (free) and 55, leaving Open's budget at
  1295 where its sixteen RwD3D9SetRenderState expansions need 1287 to 1291 (a 76-node callee is expanded while the
  budget is 76 or more). Each `return TRUE;` costs 3 (2 + the constant), so as RwBool functions they're 100, 100, 24
  and 58 and Open's budget is 1290: same bytes. A closing `return;` costs 1 (1292, one expansion too many). Those
  returns are read by no caller and d3d9device.c's out-of-line D3D9ClearCacheShaders/Matrix are void, so they only
  steer the budget; other mixes fit too (only two returning TRUE, Open's test bare: same bytes, aud58). The split and
  its returns stay FAKEMATCH #2167.

An expanded body isn't quite its statements written out, which is how the bytes can still show that a function was
there: its labels are numbered when the caller is compiled, its call refers to the arguments right to left
(docs/symptoms/2026-11-24-1430), an expression argument becomes a `$T` parameter, and its locals keep a frame region
of their own.

Where the callee-saved registers are pushed shows nothing. An earlier version of this file said a copy's registers are
pushed at its entry, after the caller's early returns, and in the prologue when the same test is written out in a
block. But VC6 also pushes written-out code's callee-saved registers after an early return. A loop written after
`if (k == 0) return -1;`, in a block or not, pushes ebp and esi after the return exactly as the same loop as a
once-called static does, and _rwD3D9DecompressDXT1 with DecodeColorBlockDXT1 written out still pushes ebx, ebp and edi
after its `yblocks` test (aud58, #4133). Only the labels, the argument order, the `$T` parameters and the frame regions
tell an expanded copy from text
([11-25-1543](2026-11-25-1543-vc6-pushes-callee-saved-registers-after-an-early-return-in-written-out-code-too-so-only-labels-argument-order-t-parameters-and-frame-regions-show-an-expanded-copy.md)),
and #2167's split has none of them
([11-25-1543 (budget)](2026-11-25-1543-an-inline-budget-that-fits-shows-a-shared-start-was-out-of-line-but-not-how-many-functions-it-was-or-what-they-return.md)).
