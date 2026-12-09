# 2026-11-18: StencilShadows.cpp's invented helpers dropped (#3054)

**Done:** `HasExploded`, `HasBeenShattered`, `IsInvisible` and `HasShadowTriangles` are gone. sub_70F950 reads the
three flags into bool locals and returns their `||`; ListEntities's two sites write HasShadowTriangles's test out with
a `CColModel *pColModel` local (a `continue` in ListEntitiesInList, an early `continue` on a null vehicle in the pool
loop). The whole file, `try-func.py --all` and the build match.

**Learned:**
- In sub_70F950 each flag is shifted down and tested (`shr; not; test dl, 1` for the visible bit): that's a bool
  materialised from the bitfield before the test. Tested straight in the return, cl 13 tests the bits in place
  (`test al, 0x40`), and a `(bool)` cast doesn't change that, but bool locals give the original's code, short-circuit
  and all (cl drops the later loads behind the jumps). So the helpers weren't standing for unknown member inlines.
- tag2's "grows past its slot" for HasShadowTriangles written out no longer holds: written out at both sites with a
  pointer local, ListEntities's bytes are the original's.

**Next:** nothing tagged #3054 is left.
