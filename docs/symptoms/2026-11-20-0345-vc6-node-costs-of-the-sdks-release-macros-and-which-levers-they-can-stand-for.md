# VC6: what the SDK's release macros cost the inliner, and which tagged levers they can stand for

Family: calls

**Symptom:** a RenderWare function needs a few more or fewer front-end nodes for VC6's inliner to make the SDK object's
decisions (docs/decompiling.md#vc6s-inliner), and the tagged fix is a code-free spelling such as `!= 0`, `!= NULL` or
braces (#2167, #2316). The question is whether RenderWare's own text, which is full of RWFUNCTION, RWASSERT, RWRETURN
and MACRO_START/MACRO_STOP, gives the count naturally.

**Measured** (crH, 2026-11-20: the logging VC6 with `/O2 /G5 /Ob2`, the `size=` of each function's `inline` line, with
the release definitions from rpdbgerr.h pasted in, as rwcore.h doesn't define them):

| SDK text (release) | Nodes |
|---|---|
| `RWFUNCTION(RWSTRING("f"));`, `RWAPIFUNCTION(...)`, `RWASSERT(x);`, every `/* No op */` macro in rwplcore.h/rwcore.h | 0 |
| `RWRETURNVOID();` closing a void function (`return;`) | 1 |
| `RWRETURN(x);` for an integer or pointer x, against `return x;` | 0 |
| `RWRETURN(x);` for a float x (`return(x)`, a bracketed float) | 1 more |
| `RWERROR((E_RW_NULLP));` (do/while, an RwError local, two stores, a call) | 29 |
| `MACRO_START { } MACRO_STOP` (an empty `do { } while (0)`) | 7 |
| `RwV3dCrossProduct(o, a, b)` (the macro) against the same three statements written out | 135 against 101: the do/while's 7 and 27 for its nine bracketed float products |
| braces round a one-statement body | 2 |
| `p != NULL`, `NULL != p`, `a != 0`, `FALSE != a`, `a > 0`, `a == TRUE` against `if (p)` / `if (a)` | 2 |
| `!!a` in a test, a cast to the type it already has (`(RwBool)i`, `(int)i`) | 0 |
| a cast to another type (`(unsigned)i`, `(int)p`, `(int *)p`) | 1 |
| an empty then-arm, `if (a) { } else { s }` against `if (!a) { s }` | 4 |

Pitfall: a test file that includes only rwcore.h and writes `RWFUNCTION(...)` compiles it as a call to an undeclared
function (C allows it), which costs 6 nodes and a call. Paste rpdbgerr.h's release block first.

**What this settles for the tagged levers:**
- The release macros add nothing but a closing `RWRETURNVOID()` (1) and RWRETURN's bracket round a float (1). Every
  other code-free node in an SDK file comes from braces, explicit comparisons, casts to another type or float brackets,
  which nothing in the binary tells apart.
- #2167 (_rwD3D9RenderStateOpen, 7fcac0): Open needs 762 to 764 with the 237-node common part, and is 760 with
  `if (stage)`. A closing `RWRETURNVOID()` is 1 (fm6 measured bytes and saw no change, which is right: 761 still fails);
  with one in the common part too it's 761 against 238, budget 1284, below the 1287 needed. So the SDK's macros don't
  reach the window without another code-free node, and Open's `!= 0` stays one of several forms. Reset never needed its
  copy: with `if (stage)` it's 865 (budget 1730, 1493 after the common part, inside its 1444 to 1514), and the log
  still has its first 19 RwD3D9SetRenderState calls expanded and no sampler call, as the SDK object. So Reset's test is
  bare now and only Open's is tagged.
- #2316 (MatFXMaterialStreamRead, 811410): 510 with braces, window 515 to 527. The function returns pointers, so
  RWRETURN adds nothing, and no release macro adds 5 to 17 nodes without code. Explicit comparisons (or 3 to 8 of them
  anywhere) stay the only way, so the tag stays.
- #2864 (PlaneSectorStreamRead, 763310): its empty then-arm is 4 nodes, but there it's the layout, not the size, that
  needs it. Its badVersion flag is needed in every subtree arm: of the 16 ways to test the `||` in the arm's own `if`
  in some arms and through the flag in the others, only all four through the flag is 0 (one plain arm: 39 to 85
  instructions off; all four plain: 76).

**Try:** before tagging a code-free node lever in a RenderWare file, count the SDK text first: a closing RWRETURNVOID()
in each void function and RWRETURN's float bracket are the only free nodes the SDK's own macros give. Test files:
`~/.cache/gtasa-pc/research/crH/keep/m2.c` (macros) and `m3.c` (casts, the empty arm); bare.c and ret.c are
d3d9rendst.c with Reset bare and with a closing return in Open, for the logging VC6.
