# VC6: only `volatile` keeps a read from being folded, and no SDK text reads a plain value through it

Family: locals

**Symptom:** a RenderWare (VC6) FAKEMATCH reads a value through `*(volatile T *)&x` (#2666, #2668, #3024, the skin
blends' D3D9SKINVOLATILE in #2715 #2762 #2799), and a natural spelling with the same effect is wanted.

**Measured** (crH, 2026-11-20, black box: the project's VC6 through `tools/logging-cl.py --vc6` with `/O2 /G5 /Ob2`,
small C files, the asm listing and the logged inliner sizes; `*v&x` below is `*(volatile T *)&x`):

- **What a volatile read does.** It's a fresh load each time: never forwarded from a store or a register, never
  common-subexpressioned (`*v&p[1] * *v&p[1] + p[1]` loads p[1] twice and then folds the plain third read into
  `add eax, [ecx+4]`, where the plain form loads once and factors it to `lea; imul`), and never folded into an
  instruction's memory operand: VC6 loads it into a scratch register first (`mov al, [ecx+1]; sub bl, al` where every
  plain form gives `sub bl, [ecx+1]`). Volatile reads keep source order among themselves (`*v&g4 + *v&g2 + g1` loads g4
  before g2) but not against plain reads: VC6 still sorts the plain operands by rank around them, and a volatile read
  into a local is issued where the local is used, after other loads. The variable it reads keeps its register for its
  other uses (it isn't made address-taken). It costs the inliner one node (the cast); a `volatile` local costs nothing
  more than a plain one with the same initialiser.
- **No other spelling does any of that.** Each of these compiles to the plain copy's code, folded: `*(int *)&a`,
  `((int *)&a)[0]`, `int *p = &a; x = *p;`, `(int)(unsigned)a`, `const int x = a`, `x = a; x = x;`, `a = a;`, `a + 0`, a
  call between the copy and its use. A union with a volatile member gives a store and a reload, not a read of the
  variable (a different instruction pair).
- **A byte chain** (`dst[2] = 0xff - dst[3] - dst[1] - dst[0]` after three inlined `RwFastRealToUInt32` stores, the
  InstWeights D3DCOLOR shape): twelve plain spellings give identical code, `sub bl, [ecx+1]; ...; sub bl, [ecx]`. That
  includes the statement split through memory (`dst[2] = 0xff - dst[3]; dst[2] -= dst[1]; dst[2] -= dst[0];`, VC6
  forwards the stores), a byte local with `-=`, `(u8)(...)` and `(u32)` casts on the terms, `255 - (a + b + c)`, the
  other term orders, a second pointer. Only the volatile reads give `mov al, [ecx+1]; sub bl, al`.
- **A float read** (InstTangent's x block, 754e20, compiled from the file's own text in one VC6 run of 19 copies, scored
  against the exe): `cp.y * (((RwReal)1) / cp.x)` and the other casts of 1 the SDK's macros write, brackets round either
  operand, `(1.0f / cp.x) * cp.y`, and RwFabs or a cast on the test all give the plain bytes (37 lines off);
  `cp.y / cp.x` and brackets round the whole product are worse (42 and 48). Only the volatile read is 0. Volatile
  doesn't stop VC6 factoring a sum (`f1 * *v&f2 + f3 * f1` still comes out `(f2 + f3) * f1`). The other #3024 part, the
  tangent pointers, has no plainer form either: `tangents[a].x -= t` with no pointers is 283 lines off, the pointers set
  c, b, a 245, one pointer re-pointed before each update 279, set after the x block's cross product 279; `tangents + a`
  is the same as `&tangents[a]`.
- **The SDK's own volatile.** rwplcore.h has exactly one:
  `union RwSplitBits { RwReal nReal; volatile RwInt32 nInt; volatile RwUInt32 nUInt; }`, "NB volatile keyword required
  for VC5.0 to ensure a reload - AMB", used by the rwMat02Inv/rwMat03Inv/rwMat04Inv macros (`determinant.nInt != 0`) and
  bavector.c's square-root tables to read a float's bits as an integer. That is the only volatile read RenderWare's
  headers can put in its text, and it reads an integer view of a float (rtpng.c's volatile locals are another matter:
  they're kept across libpng's setjmp). None of the tagged reads is one: numVerts and numTriangles are integers,
  InstWeights' operands bytes, cp.y and the skin normals floats used as floats. So the SDK backs none of them, and every
  one stays a FAKEMATCH.

**Try:** don't look for a plain spelling of a volatile read under VC6: there isn't one, so a tag that only replaces the
volatile with a cast, a pointer, a copy, a union or brackets is the same code or worse. A volatile read stands for
something else in the original's text: another statement order, another variable, a value read after a store the
original made. Find that instead, as with lockedSinceLastInst's `|=` (2026-11-16-0731). Test files are in
`~/.cache/gtasa-pc/research/crH/keep/` (e1.c copies, e2.c/e5.c/e6.c ordering, CSE and store forwarding, e4.c byte
chains, v2.json and v3.json the InstTangent forms for `run.sh`).

**A store before the read isn't the stand-in where the volatile moves a rank (vcv, 2026-11-25).** VC6 has no
type-based aliasing, so a store through any pointer, a call or an `__asm` block (an inlined `RwFastRealToUInt32`) does
make it read again
([11-25-1407](2026-11-25-1407-vc6-has-no-type-based-aliasing-so-any-pointer-or-global-store-struct-copy-call-or-asm-block-makes-later-pointer-reads-load-again.md)).
But the re-read keeps the first read's address temporary and rank, so at the rank sites (#2668, #2715, #2762, #2799)
"a value read after a store the original made" gives the plain order
([11-25-1407](2026-11-25-1407-a-vc6-re-read-forced-by-aliasing-keeps-its-address-temporary-so-only-volatile-gives-a-read-a-rank-of-its-own.md)).
It can still be the answer where the volatile only stands for a reload.
