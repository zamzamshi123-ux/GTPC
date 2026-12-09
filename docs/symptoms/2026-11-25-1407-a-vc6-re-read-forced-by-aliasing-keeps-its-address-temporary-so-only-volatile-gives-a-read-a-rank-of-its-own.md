# A VC6 re-read forced by aliasing keeps its address temporary, so only `volatile` gives a read a rank of its own

Family: order

**Symptom:** a VC6 float or byte sum loads its operands in another order than the SDK object, and a `volatile` read
(D3D9SKINVOLATILE, `*(volatile T *)&x`) is what matched. The volatile moves the operand's rank
([11-21-0652](2026-11-21-0652-vc6-a-volatile-read-is-a-rank-lever-it-outranks-every-plain-read-and-the-fresh-load-follows-from-the-order.md)),
so the natural form you want is something else that makes VC6 read the value again with a new rank: a store, a call
or a struct copy between the two reads.

**Try:** don't. A re-read caused by aliasing
([11-25-1407](2026-11-25-1407-vc6-has-no-type-based-aliasing-so-any-pointer-or-global-store-struct-copy-call-or-asm-block-makes-later-pointer-reads-load-again.md))
gets no new temporary. VC6 keeps the address temporary it made at the first use and only issues the load again. In
rpD3D9SkinGenericMatrixBlend1Weight (7ca240) `m+32` is `tv325` both in the point's z line and, after three float
stores through `vertices` and `normals`, in the normal's z line. Its late rank, `[tvN+0]` with N mod 4, is the
first read's. So stores, calls, `__asm` blocks and struct copies can't change an operand order. The only re-read with
a rank of its own is a volatile one (`op605`: `1.001b` in a byte sum, `2.401d` in a float product). vcv proved these
blocked with this (2026-11-25, no PR; numbers posted on each issue):

- **#2715**, Blend1Weight (7ca240, skind3d9generic.c:182): plain is 2 lines off, in the normal's y x-term. The
  commute log has three x-terms with the same late tie. Normal x is `[_matrix$10]` against `[_originalNormals$$2]`, both
  `1.4007`. Normal y is `[tv301]` against the input, and normal z `[tv325]` against the input. The exe loads the matrix
  in x and z and the normal in y. y and z are in identical rank situations (both temporaries are 1 mod 4, and both
  are 102 against 1 in the first pass), so no symbol number for the normal pointer can split them. Only renumbering
  `tv301` (`m+16`, made in the point's y line) apart from `tv325` (`m+32`, the point's z line) can, which means paren
  nodes in the point's x and y lines. Measured: `RwV3dDotProduct((const RwV3d *)&matrix->_21, originalNormals)` in the
  normal's y line, either argument order, 2 (as plain); all three normals as dot products 20 and 22; a struct copy
  `const RwV3d normal = *originalNormals` 44 (it goes to the frame); a `const RwV3d *normal` local 14; a local output
  pointer 2; output and input pointer locals 8; 36 bracket mixes of the y line's products all 2 (the bracket is folded,
  [11-25-1407](2026-11-25-1407-vc6-strips-a-bracket-or-cast-round-a-bare-pointer-read-before-the-late-operand-sort-so-its-rank-is-the-pointers-symbol-number-mod-8.md));
  64 mixes of brackets round whole right-hand sides of the point lines, best 2, the rest 6 to 20.
- **#2762**, the general blend (7c9da0, skind3d9generic.c:27) at five call sites, and **#2799**, Blend2Weights
  (7ca410, skind3d9generic.c:275): the same tie between a temporary and a bare read. The volatile operands are the
  normal (parameter 2) or the matrix temporary's reads that tie in the late pass. The point lines get `in->x` first
  only because originalVertices is parameter 4 (`8007h`, above the matrix temporary's `4007h`), and originalNormals
  is parameter 2 (`4007h`), a tie. The signature is the SDK's, so no plain text moves those numbers. Android's
  x86matbl.cpp forms (indexed inputs, 1116 bytes,
  [11-18-2132](2026-11-18-2132-vc6-general-skin-blends-normal-y-and-z-lines-need-the-normals-operand-first-and-no-natural-text-gives-it.md))
  don't apply.
- **#2668**, InstWeights (752320, d3d9vertexdeclaration.c:179): D3DCOLOR's remainder needs its `dst+1` and `dst`
  temporaries at classes (1, 0), from plain (3, 2) (`tv967`, `tv1026`). The ranks: `_res` `2.451b`, the reads `2.c022`
  and `2.8022`, the volatile `1.001b`. All 24 orders of each case's then-arm stores (46 measured) are emitted as
  written and come to 15 lines (plain 13), with no renumbering. fmd's parity proof
  ([11-24-1430](2026-11-24-1430-vc6-statement-shapes-move-a-functions-address-temporaries-together-so-their-parity-holds.md))
  stands. **Lead:** a forwarded `dst[3]` term that is a tree of size 3 or more, rather than the leaf `_res`, would rank
  first and leave the reads in the exe's order (`dst+1` `c022` before `dst` `8022`). No natural form that does it was
  found, and UBYTE4N would still need its own renumbering.

So for a volatile that only moves a rank, look only for what renumbers temporaries (paren nodes, an earlier
statement's temporaries) or a pointer's symbol number. Anything that only forces a reload is the plain code.

**Since r4e (#4162, 2026-11-26):** a plain bracket does renumber the temporary, when it goes in the
statement that first makes it. Grouping the point line's first two terms, `(a + b) + c`, takes `matrix+16` from
tv301 to tv296 in Blend1Weight and `matrix+32` from tv969 to tv964 in the general blend, and the volatiles of #2715 and
#2762 go. The re-read is still the plain code, as above, but "only `volatile`" no longer holds
([11-26-0033](2026-11-26-0033-vc6-grouping-a-sums-first-two-terms-in-the-statement-that-makes-an-address-temporary-renumbers-it-so-a-plain-bracket-can-replace-a-volatile-rank-read.md)).
