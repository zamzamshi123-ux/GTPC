# 2026-11-15: frame gaps, second pass (frame2)

**Matched:** `sub_70fae0` (70fae0) and `someShittyCrash_afterCarBlownUp` (710310), StencilShadows.cpp (#300).
The frames of both were 12 bytes bigger than the original's. Read slot by slot (realign.py, then `frame-model.py
original`, adding up each original offset's references), the original's frame isn't in the order the
references-per-byte quicksort gives. Two runs are each sorted, and nothing ever touches -204. That only holds together
if the triangle's points are one object and the edge loop's points share its slot as a 48-byte one (symptom 0939). The
rest came from reading which slot each instruction used:
- vecOrigin and vecTip in a block of their own. They're then not EH-alias-live, so they share with vecFarA and vecFarC.
- One index per loop (the original has two slots).
- The far points computed A, B, C. The original's computing instructions and storing instructions pointed at different
  slots, so the computation and the stores are in different orders.
- numTriangles before pEdges and the point pointers before numPoints: the order of four stores.
- `+= 3` in both arms (symptom 0940).

Steps, in bytes: 1705 -> 24 (frame 0x148) -> 16 -> 0. 710310 took the same changes: 1780 -> 0. Kit:
build/f2/fv.py (logging compile of a variant copy and frame-model show), build/f2/tv.py (try-func variants) and
build/f2/tdist.py (masked instruction-text distance), in .wt/frame2.

**Closer:** `sub_5d8590` 8 -> 4 bytes with a bracket round the move test's x*x. Left: the dot product's x term.

**Notes only:** `CWaterLevel::RenderHighDetailWaterRectangle_OneLayer` (6e91d0). The four Start*Waves locals are real
memory locals: `volatile` on them gives the original's frame and 97 bytes. The forms that should stop copy propagation
naturally (non-const, the member read directly, a CRenPar copy, a pointer, a reference) change nothing. P1.m_Z and
P4.m_Z are read from the parameters in both builds, so the parameters don't escape.

**Scan:** of the 72 game drafts, those whose first difference is a slot are 41da30 (c1 numbering, studied by
#2553/#2565), 60dc50 and 4c8e60 (not frame-only: their instructions differ), and ones held by other agents (588050,
557530, 4caea0, 5ea220). Those whose `sub esp` differs: 563950 (#2561: a late-folded reader), 5dad00, 6669d0 (x87),
5d9900 (EH) and 6e91d0.

**Next:** a natural 48-byte object for 70fae0's edge points (#2611). For 6e91d0, what keeps cl from propagating a
by-value parameter's member copied through an inline getter.
