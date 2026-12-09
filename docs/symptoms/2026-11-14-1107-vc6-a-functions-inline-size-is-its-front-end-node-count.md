# VC6: a function's inline size is its front end's node count, and the budget replays exactly

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.

Family: inlining

**Symptom:** RenderWare (VC6): a draft expands a callee the original calls, or calls one the original expands, and the
logged inliner sizes have to move by a few nodes, but it isn't clear which spelling moves them or by how much.

**The rule, from C2.DLL (9044) and the logging compiler.** The size in the `inline` and `caller` lines isn't C2's: C2
reads it from the IL into the word at +62h of the function's symbol (`10741f59`, `1074237e`) and never changes it, so
it's the front end's count of the nodes in the function's trees, before any optimisation. Measured on about 170 one-line
functions with the logging VC6, every count below is exact (each was checked by building functions of a predicted
size, 40, 41, 65, 67, 91, 92 and 100, which the log gave exactly):

| Part of the source | Nodes |
|---|---|
| a void function with no parameters, `{ }` | 11 (the return type changes nothing) |
| each parameter | 1 |
| a declaration | 0, or as an assignment if it has an initialiser (`int l = 1;` is 4) |
| an expression statement | 1 + the expression |
| a `{ }` block inside the function | 2 |
| `if (c) s` / `else s` | 2 + c + s / 2 + s |
| `while (c) s`, `do s while (c);` | 4 + c + s |
| `for (;;) s` / `for (i = 0; i < 4; i++) s` | 3 + s / 18 + s |
| `switch (e) { }` | 8 + e, then `case k:` 3 (another label on the same statement 2), `default:` 1 |
| `break;`, `continue;`, `goto L;`, `L:` | 1 each |
| `return;` / `return e;` | 1 / 2 + e |
| a constant, or anything the front end folds to one (`1 + 2`, `-1`, `NULL`, `(int *)0`, `sizeof x`) | 1 |
| a variable read / written or its address taken (`&x`) | 2 / 1 |
| `a = b` | 1 + a + b |
| `a += k`, `a \|= k` / `a++`, `++a` (`g++;` is 4) | 1 + a + k / 1 + a + 1 |
| a binary operator, a comparison, unary `-` or `~` | 1 + its operands |
| `&&` / `\|\|` in a condition | 1 / 2 + its operands |
| `!x` in a condition / as a value | x / 1 + x |
| `c ? a : b`, `(a, b)` | 2 + c + a + b, 1 + a + b |
| an explicit cast, even one that makes no code (`(unsigned)i`, `(int *)p`) | 1 + its operand |
| an implicit conversion (int to float, char to int, void * to T *) | 0 |
| `*p` read / written | p + 1 / p |
| `s.m` / `p->m` read, `s` a struct variable, `p` a pointer one (written: one fewer) | 4 / 5 |
| `a[2]` / `a[i]` read, `a` an array variable (written: one fewer) | 4 / 7 |
| `f(x, ...)` / `fp(x, ...)` through a pointer | 3 / 4, + 1 + each argument |
| brackets round a float or double expression, each pair | 1 |
| brackets round an integer or pointer expression | 0 |

So a bare test (`if (p)`, `if (!p)`) has no node for the test, and `p != NULL`, `NULL != p`, `p == 0` add 2 (the
comparison and the constant): that's #2312's `!= NULL` texture tests. A bracketed float keeps a node where an integer
one doesn't: that's RWRETURN's `return (x);` adding 1 to a float getter only (#2319). A block is 2, so braces round a
single statement add 2. A read is two nodes (the address and the load) where a written variable is one.

**What C2 does with the sizes** (names are in `/home/owner/.cache/gtasa-pc/ida/vc6/C2.DLL.i64`):

- `10740f87` (vc6inl_Function): budget = 2 × size, 1000 if that's 1000 or less, at most 35000; total = size.
- `107389ac` (vc6inl_ListCalls): the function's expandable calls, in IL order (the order of evaluation: a call in an
  argument comes before the call it's passed to), and their count.
- `107388f3` (vc6inl_Walk): for the i-th call of n, `left` = n − i (every listed call counts, those turned down before
  their verdict too); returns what was used.
- `1075cd39`: the arguments must fit the parameters, else no verdict and no charge.
- `1075cdd1` (vc6inl_Verdict): depth > maxdepth: no; `__forceinline`: yes; total > 35000: no; size ≤ 40 or size ≤ the
  budget left: yes.
- `1075ce23`: a later legality refusal, with nothing charged.
- `1075ceda`: unless `__forceinline`, budget −= size if size > 40, and total += size whatever it is.
- `1075cf8a` (vc6inl_WalkCopy): the callee's copy's calls, at once (depth first), with budget = what's left after the
  callee's own size ÷ `left`, truncated (`1075d06e`); then, unless the callee is `__forceinline`, budget −= what they
  used. A refusal here or in `1075d196`/`1075d1dc` keeps every charge already made.

Three of these differ from what the earlier replay (helpers/sdk/sim.py) assumed: `left` counts every listed call; a
`__forceinline` callee's copy is free, its expansions included (checked: a forceinline callee whose copy expanded two
calls of 101 left the caller's budget at 899); a refusal after the charge keeps it. With them, a replay of the log
reproduces every `budget`, `left`, `total` and verdict it prints: 0 differences on d3d9rendst.c, p2define.c, rpmatfx.c
and four scratch files. The replay is `/home/owner/.cache/gtasa-pc/ida/vc6/sim.py` (`--check` compares it with the log;
`--set f=n`, `--search`), and `win.py` there prints each function's size window against an SDK object.

**Try:** to move a verdict, count the nodes: each node in a caller's body is 2 of its budget, each node of a callee is
charged once per expansion, and a statement moved from a caller into a callee it expands is −3. Explicit comparisons,
braces, explicit casts and float brackets are the free knobs that make no code; everything above is a measured cost,
not an estimate, so compute the spelling before compiling it.
