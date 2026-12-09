# 2026-11-21: lnk, can LINK 7.0 link the matching exe? (ROADMAP.md, Phase 2)

**Done:** `tools/link7.py`, a measurement and not a build. After build.py, it links the build's objects unchanged
with deps/vc7's LINK.EXE 7.0. cl's objects of src/ go in as cl wrote them (not the readied copies), with ML's of src/'s
asm, what's left of asm/, libjpeg's objects and the .res. They're ordered by the original's object order, which comes
from each object's first own function in the reference link, and the libraries go in as archives. It writes the
command line (build/link7/link.rsp), the order (objects.txt), an object of weak externals for the names only
config/aliases/ joins, and with `--order-file` an `/ORDER` file of every function in the original's order. `--compare`
measures the result and the sources' order. `--emulate-order` reorders each object's section table to the original's,
which stands in for sources in the original's order. Findings are in docs/decompiling.md#linking-with-link-70, the
symptom file of 19:29 and ROADMAP.md's Phase 2.

**Learned:**

- The original is LINK 7.0's plain layout. Object order holds in .text and in `.text$yc`, and LINK's `$` grouping
  places funclets, initialisers, EH tables (`.xdata$x`), `.CRT$X*` and `.bss` where the original has them. Import
  thunks fall in pull order, and the output section order is the original's once HASP4's `_TEXT_HA` object comes first.
- The original used `/OPT:NOREF`, because unreferenced game functions are kept, and no `/ORDER`. LNK4037 refuses static
  functions, 483 of 16,823, and HASP4 isn't COMDATs.
- RenderWare, libpng and zlib were libraries, as their code is interleaved with D3DX's in pull order. libjpeg was the
  project's own objects.
- cl 13 has no `/Gy-` (D4002). `/O2`'s `/Gy` is always on.
- LINK 7.0 has no `/ALTERNATENAME`, and ML 7's `ALIAS` can't take a name with `?$`. A COFF weak external (search alias)
  written directly works.
- What's in the way is the sources, not LINK. 191 objects emit their own functions in another order (1,660 to move), and
  1,379 .text COMDATs would come from another object. 66 names only aliases join (10 of them into another object's
  data), and RenderWare isn't a library. With the section tables reordered, 829 of 879 objects' code comes out laid out
  as the original's, against 632.

**Decided:** the build stays on ld. LINK can't reproduce the exe from today's sources, and no linker option gets
around that: the order has to come from the sources. link7.py stays as the measure to steer that work by. The PE
header (the dump's) and the IAT's values stay post-link passes for any linker, and the SecuROM pass is a file rewrite
that can be a post-build step.

**Next:** per-file source order (it's count-fragile where a file has fragile functions), then which files emit which
inline copies, the 10 names, and RenderWare as libraries in the original's member order. link7.py --compare says how far
each step got.
