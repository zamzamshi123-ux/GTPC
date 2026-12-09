# VC6 has no type-based aliasing, so any pointer or global store, struct copy, call or `__asm` block makes later pointer reads load again

Family: locals

**Symptom:** a RenderWare (VC6) function reads a value through a pointer again where you'd expect it reused, or reuses
it where the original reads it again, and a tag (a `volatile` read, a copy, an extra pointer) is there to get the
re-read. Before treating a re-read as invented, check whether VC6 would make it anyway. Seen in round 3's VC6 work on
#2668, #2715, #2762, #2799 and #3024 (vcv, 2026-11-25, no PR), each proved blocked.

**Try:** know what kills a value read through a pointer. vcv measured it on minimal files with build.py's RenderWare
flags (`/O2 /G5 /Ob2`) and the logging C2 (`~/.cache/gtasa-pc/fm/vcv/m/alias.c`, `asm.c`):

- Any store through a pointer kills every value read through a pointer, whatever the types: a float store, a byte store
  and an int store all make a later `*q` load again. VC6 has no type-based aliasing.
- So does a store to a global (`gi = 1`), a struct copy through pointers, a call and an `__asm` block. A float value
  live across a call goes to a frame slot (`mov [r], eax`, the call, `fld [r]; fadd [esi]`).
- A store through the same base at a different offset doesn't kill it: `p->y = 1` keeps `p->x`.
- A local is never read again because of a pointer store unless the pointer was formed from it. VC6 tracks
  `RwReal *p = &v.y`, but after `use(&v)` it still forwards `v.y = 2` across `*p = 1` through a parameter.
- A macro that names its argument twice (`#define SQ(x) ((x) * (x))`) is one load. Only an aliasing store between the
  two uses makes VC6 read it twice.

So a re-read after any of those is natural and needs no tag. In _rpD3D9VertexDeclarationInstWeights (752320, #2668)
the reloads of `dst[1]` and `dst[0]` in the byte remainders each come after an inlined `RwFastRealToUInt32`, which is
an `__asm` block
([11-25-1407](2026-11-25-1407-an-inlined-rwfastrealtouint32-is-an-asm-block-so-vc6-treats-it-as-a-call-for-memory-and-the-x87-stack.md)).
`dst[3]` is stored after the last one, so it's forwarded (`_res`). What the tag buys there is order, not the loads
([11-25-1407](2026-11-25-1407-a-vc6-re-read-forced-by-aliasing-keeps-its-address-temporary-so-only-volatile-gives-a-read-a-rank-of-its-own.md)).
The harness is `~/.cache/gtasa-pc/fm/vcv/h/` (`vc.sh`, crQ's one-file VC6 compile with the logging C2; `par.py`
for parallel variants; `exedis.py` for one function of the exe).
