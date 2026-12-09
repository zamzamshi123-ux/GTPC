# VC6: grouping a sum's first two terms in the statement that makes an address temporary renumbers it, so a plain bracket can replace a volatile rank read

Family: order

**Symptom:** a VC6 float product loads its operands in the wrong order, because its matrix operand is an address
temporary (`matrix+16`, `matrix+32`) whose late rank, `(N mod 4) * 4000h + 7`, ties with or loses to the bare
pointer read it is multiplied by. Only a `volatile` read gave the right order
([11-25-1407](2026-11-25-1407-a-vc6-re-read-forced-by-aliasing-keeps-its-address-temporary-so-only-volatile-gives-a-read-a-rank-of-its-own.md)).
The skin plugin's generic blends were matched that way: `_rpD3D9SkinGenericMatrixBlend1Weight` (7ca240, #2715),
`_rpD3D9SkinGenericMatrixBlend` (7c9da0, #2762, its four volatile macros) and `Blend2Weights` (7ca410, #2799).
Single-statement searches over the product's own statement found nothing.

**Try:** bracket the statement that first makes the temporary, not the one that reads it. VC6 numbers an address
temporary where it is first made (the point's line) and keeps that number for every later read (the normal's line,
and in the general blend all five call sites share one, tv964). Grouping a sum's first two terms there, `(a + b) + c +
d`, renumbers the temporaries made in that sum by an odd step without moving the other rows' temporaries much. r4e
(#4162) measured it with the logging C2 and landed it (main's skind3d9generic.c:34-40, the general blend's macros;
181-182 and 192-193, Blend1Weight's point y and normal y; #2715 and #2762 closed):

- Blend1Weight: the point y line `(m21*x + (m22) * (y)) + (m23*z) + m24` takes `matrix+16` from tv301 (1 mod 4) to
  tv296 (0 mod 4), so originalNormals (4007h) now outranks it and the normal y loads the normal first. Together with the
  normal y `(m21*x + m22*y) + m23 * (z)` the volatile goes. This came out of a targeted search: 1008 of 3456 point-y
  forms fix the normal y, 525 combinations are exact, and minimising leaves 12 brackets.
- The general blend: the PZ macro `((_m)->_31*(_in)->x + ((_m)->_32) * ((_in)->y)) + (_m)->_33 * ((_in)->z) +
  (_m)->_34` takes `matrix+32` from tv969 to tv964 (0 mod 4) at all five sites, and with NX/NZ's brackets the four
  volatile macros go (17 brackets after minimising, from 21). D3D9SKINVOLATILE is left only in Blend2Weights.
- Blend2Weights (#2799) is down from 61 wrong loads to 8 with no volatile, but not matched. Three products are left: the
  one-bone `vertices->z` z-product, the one-bone `normals->x` term order and the w1 `vertices->y` y-product. The next
  step is the same targeted search on the statements that make those temporaries. **Since (v6r, b2w, round 4b):**
  that 8 used leaf brackets round single operands and doubled product pairs, and cut down to readable brackets it is
  76 lines off. With natural term order the best readable form is 4 lines off, and the one-bone normal x can't be
  reached in natural order at all. With its y-product added last, two forms match with no volatile, and they wait on
  the maintainer
  ([11-26-0320 term order](2026-11-26-0320-vc6-ranks-a-product-by-its-operands-classes-and-where-no-natural-order-bracketing-ranks-a-sums-terms-right-only-term-order-can.md)).

Row-pointer locals (`const RwReal *row1 = matrix->m[1];`) also give each row's bare read its own symbol class. But
Blend1Weight's normal y needs row1's symbol number to be 0 or 1 mod 8, and none of 64 natural declarations gives it.
Brackets can't fix a bare-versus-bare product either, because VC6 strips them. The search order that worked for these
float sums is: filter forms on the x-products' load order (cheap to read off the disassembly), then exhaust the later
statements, then minimise the brackets. VC6 numbers temporaries per function, so many renamed variants can share one
logging compile (r4e's `fm/r4e/k/srch.py`, about 10 times faster, with the same scores).

libGTASA has no D3D9 code, so its columns can't decide these brackets. Its one shared SDK function, MBR's
`_rpSkinGenericMatrixBlend` (x86matbl.cpp), does show that the SDK writes the per-vertex blends as multi-statement
macros: each blend's 24 to 27 float operations sit on one row at the macro call's column (358:13, 365:17 and so on,
libGTASA's). That backs #2762's macro structure, but not anything inside the macros.
