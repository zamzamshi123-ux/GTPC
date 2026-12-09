# 2026-11-15: fifth FAKEMATCH pass (fmE5): the RenderWare tags against VC6's rules and libGTASA's rows

**Done:**
- #457: rtbmp.c's BMPWriteRow is static again, as in Android and rtbmp.obj, under Android's call tree
  (RtBMPImageWrite -> BMPEncode -> BMPWriteFileHeader / BMPWriteInfoHeader / BMPWriteBits -> BMPWriteRow) with Android's
  `return 0;`s and dead `nbyte` locals. VC6's inliner then gives BMPWriteRow (342) a budget of 337 at depth 3, and the call
  stays. Without the extra statements the budget is 355 (tree only) or 343 (nbyte locals only).
- #993: the MXCSR `__asm` is the original's. VC6 narrows every C and/or of that mask to a byte op (test below), so the
  dword `and eax, 0FFFF7FFFh` / `or eax, 8000h` only come from the assembler. The tags became notes.
- #2275: MatrixMultiply is libGTASA's text (rows 205-251, three lines per element, four for pos): every product
  bracketed, one bracket round the sum with RW's `( (` spacing, pos last. With `(((` (the other reading of the columns) it
  is 88 bytes off; with no outer bracket 92.
- #2325: VectorMultPoints' two extra brackets per pos sum sit where libGTASA's columns have spaces (after the `=` and the
  `+`); `line-diff` has no hunk left. Both placements (and pos bracketed or not in MatrixMultiply) give the same bytes,
  as only the count matters to VC6.

**Learned:** see the three symptom files of this time. The VC6 narrowing test (build/fm5/t/mx.c in the worktree):

```c
void f1(void) { unsigned int m; __asm { stmxcsr m } m &= ~0x8000; __asm { ldmxcsr m } }   /* and ah, 7Fh */
void f2(void) { unsigned int m; __asm { stmxcsr m } m |= 0x8000; __asm { ldmxcsr m } }    /* or ah, 80h */
unsigned int f4(unsigned int m) { return m & 0xFFFF7FFF; }                                  /* and ah, 7Fh */
void f6(void) { g &= ~0x8000; }                                                              /* and ah, 7Fh */
```

**Not changed (requirements recorded in nearmiss/fakematch-triage.txt):**
- #2387 5f5d80: the original keeps ms_fPedNominalRadius in st for the three products (the operator*= parameter isn't
  copy-propagated); libGTASA's 2114 row is one column right of Android's `wInitial *= ms_fPedNominalRadius` (one more
  character before the global), but `(ms_fPedNominalRadius)` compiles the same as the bare global.
- #2387 4a2c40: the original copies m_pos (from esi) before the time step's product; cl evaluates operator-'s right
  operand first, so Android's one-expression form (DWARF: the block has code on mobile and only vecCurrOffset /
  vecPrevOffset) takes the m_vel address first, either operand order of the product.
- #2331: Android's `?:` select puts a jmp between two arms; the original's copy is one fld/fstp ahead of a je.
- The other RW tags (#1973 #2167 #2265 #2291 #2316 #2462 #2486 #2538 #2547) are D3D9-only, macro-row or budget-window
  questions where libGTASA has no row to read; game tags #1067 #2238 #2504 #2610 #2611 #2625 have no new rule.

**Next:** read other RW drafts' and tags' rows character by character for bracket-or-space slots (CameraSync's
non-macro lines, bacamera.c's plane distances).
