# 2026-11-14: VC6's inlining decision read from C2.DLL, and its sizes measured (idavc6)

**Done**
- Read VC6's (C2.DLL 9044) inliner in an IDA copy: the budget (`10740f87`), the call list (`107389ac`), the walk
  (`107388f3`), the verdict (`1075cdd1`), the charge (`1075ceda`) and the walk of a callee's copy (`1075cf8a`). The rule is
  in docs/decompiling.md#vc6s-inliner and docs/symptoms/2026-11-14-1107-*.
- The size C2 compares is the front end's, read from the IL, so its costs were measured with the logging compiler on
  about 170 one-line functions; the table is in the symptom. Functions built to a predicted size (40, 41, 65, 67, 91, 92,
  100) logged exactly that size.
- An exact replay of the log, written from C2's code: on d3d9rendst.c, p2define.c, rpmatfx.c and four scratch files it
  reproduces every `budget`, `left`, `total` and verdict the log prints. Three things the earlier replay got wrong:
  `left` counts every listed call, a `__forceinline` callee's copy is charged nothing (not only the callee), and a
  refusal after the charge keeps it.
- Scratch checks (predicted against logged): a callee of 101 at a depth-2 budget of 113 = (899 - 108) // 7 expanded and
  at 96 refused; a forceinline callee's two expansions of 101 left the caller's budget at 899; a callee equal to the
  budget (100 at 100) expanded; 41 at 9 refused and 40 at 9 expanded, with total still growing by 40; in `q(r(a))`, r
  comes first.
- Notes on 7fe420, 811410 and 805f40. No code changed.

**Learned**
- The VC6 inline size is a node count: a variable read 2, written 1, a constant 1, each operator, assignment, explicit
  cast or call 1, a statement 1, a block 2, `if` 2. A bare test has no node, so `!= NULL` is 2 more; brackets round a float
  are a node and round an integer aren't, so RWRETURN's `return (x);` adds 1 to float returns only.
- 7fe420: whatever the form, the budget is at least 1000 and RwD3D9SetRenderState must stay 76 for the rest of the file,
  so the original charged at least 142 more nodes before ShadeMode than a form with the fog cases written in it; with
  rwsdk2's three fog statics the body must be 537-572, and the body's code-neutral spellings give at most 14 of the 65
  needed. What's missing is in the sizes of the statics and the setters expanded before ShadeMode.
- 811410: the window 515-527 is exact; `!= NULL` on the five texture tests (520) and `== NULL` on the six stream reads
  (522) both fit, so the budget proves 5 to 17 explicit nodes, not which spelling.
- 805f40: PipelineUnlockTopSort is the last listed call, so its marking changes no verdict; the RwError slots aren't the
  inliner's.

**Next**
- 7fe420: find natural forms of the fog statics and of TextureAddress/U/V, SrcBlend and DestBlend that are 129-200
  nodes bigger between them (the replay and win.py in the helpers check a size vector against the SDK object in a second).
- #2316: whether 5 to 17 nodes of explicit comparisons is enough evidence for the maintainer to drop the tag.
