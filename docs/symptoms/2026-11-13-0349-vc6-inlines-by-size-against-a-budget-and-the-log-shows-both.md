# VC6 inlines by size against a per-function budget, and the logging VC6 shows both

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-14.

Family: calls

**Symptom:** under RenderWare's VC6 (`/O2 /G5 /Ob2`) a function is expanded at a caller's first calls and called at its
later ones, or the other way round from the original, and `/d2inls`/`/d2inlt` change nothing. Seen in d3d9rendst.c:
`_rwD3D9RenderStateOpen` (7fcac0) has 34 `RwD3D9SetRenderState` calls, the original expands the first 16, ours the first 18.

**Seen**, in VC6's `C2.DLL` (13.00.9044, `P2\inline.c`) and in its log for d3d9rendst.c, batextur.c and scratch files:

- VC6's C2 never reads `-inls`/`-inlt`: it parses them into `107c4774` and `107c4778` and nothing refers to those.
- Each function has a size, counted by the front end from the source as written and stored in the IL (the word at `+62h`
  of its symbol). `10740f87` gives a function a budget of twice its size, at least 1000 and at most 35000, and
  `107388f3` walks its calls in order. `1075cdd1` is the verdict: yes if the callee is `__forceinline`, or its size is
  40 or less, or no more than the budget left; no past `#pragma inline_depth` (8) or once the function with everything
  expanded into it is over 35000. `1075ceda` takes a callee over 40 off the budget, then walks the callee's copy with
  the budget left divided by the calls the caller still has to look at, and takes what that used off too.
- `_rwD3D9RenderStateOpen` is 982 and so has 1964; `RwD3D9SetRenderState` is 76, `RwD3D9SetSamplerState` 71 and
  `RwD3D9SetTextureStageState` 114. Eighteen of the first take 1368, eight of the second 568, which leaves 28: the ninth
  sampler call and every call after it is `go=0`.
- A function of 175 or more never has a verdict, so it's never expanded (where that's decided wasn't looked for; the
  call isn't in the list `107389ac` makes). In a scratch file with functions of 135 to 196 the
  ones up to 171 had one and the ones from 175 up none, and in d3d9rendst.c `_rwD3D9RenderStateVertexAlphaEnable` (174)
  has verdicts while `_rwD3D9RenderStateTextureFilter` (203) has none.
- What a form costs, in scratch functions: a call with two constant arguments 8, a third argument 2 more, a local with
  an initialiser 5, `if (a)` 2 less than `if (a != 0)`, a block's braces 2, `do { } while (0)` 7, a closing `return;`
  in a `void` function 1, `(void)a;` 5. Parentheses, empty statements, line breaks and `/Zi` or `/Z7` cost nothing.
  The same body through a pointer to the cache entry is 69 where indexing the array each time is 76.

**Try:** run `tools/logging-cl.py` on the file with RenderWare's flags and read the `inline`, `caller` and `call` lines
([VC6's inliner](../decompiling.md#vc6s-inliner)): they give each size and the budget at each call, so the arithmetic says
how many units the original's caller or callee must differ by. Then look for the natural form with that count.
