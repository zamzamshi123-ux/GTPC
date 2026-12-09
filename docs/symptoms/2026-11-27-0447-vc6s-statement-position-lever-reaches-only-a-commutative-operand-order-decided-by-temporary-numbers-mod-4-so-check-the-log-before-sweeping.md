# VC6's statement-position lever reaches only a commutative operand order decided by temporary numbers mod 4, so check the log before sweeping

Family: floats

**Symptom:** a VC6 tag looks like CameraSync's before #4218: the instructions are right and something small is in
the other order or place. cs2's rule says every statement or arithmetic pair ahead of a vector's first read adds 1 to
all its address temporaries
([11-27-0130](2026-11-27-0130-vc6-count-scheduler-nodes-per-half-ahead-of-each-cut-and-an-address-temporarys-number-moves-by-one-per-statement-or-pair-ahead-of-the-vectors-first-read.md)),
so it's tempting to sweep statement positions.

**Try:** first check that the difference is a commute decided by numbers. v6s (round 8, 2026-11-27, no PR; zsrv's
scratch `fm/v6s`: `n/k/s1.py`, `s2.py` and `one.py` for InstTangent, `d/t1.py` for the DXT1 scan, raster's priority
breakdowns from `ida/vc6r/kit/prio.py`) applied it to VC6's two other open tags, and it reached neither:

- **#3024** (`_rpD3D9VertexDeclarationInstTangent`, 754e20): 1 to 8 nested whole-RHS pairs on `ta =`, edge1.x,
  edge1.z, edge2.x and edge2.z, ahead of the cross product: 40 forms, all plain's 29 lines with identical code. The log
  shows the numbers move (3 pairs on edge1.x: 688 to 691, 1008 to 1011, 1202 to 1205), so all four classes mod 4 were
  covered. 20 to 40 pairs push the x block's 54 nodes across the 82-node cut (31 lines, scheduling only). The x87 home
  is decided later, from liveness
  ([11-27-0447](2026-11-27-0447-vc6-decides-whether-a-float-stays-on-the-x87-stack-from-the-last-use-flags-of-the-optimisers-final-liveness-pass-and-tracks-struct-members-by-a-byte-of-their-own.md)).
- **#3039** (the DXT1 scan of RwD3D9RasterStreamReadDDS): a pure colouring gap (raster 128 against the size webs'
  160, losing a tie on order). 1 to 8 pairs round `raster->width / 4` and round RwRasterLock's result give 129 lines
  and unchanged priorities. The scan has only two temporaries (tv1673 for the height read, tv1738 for the row
  pointer). No number enters it
  ([11-27-0447](2026-11-27-0447-vc6-weighs-a-block-by-its-loop-depth-times-the-ranges-it-references-and-once-the-blocks-code-is-fixed-only-three-kinds-of-change-keep-the-bytes.md)).

**The quick test** before applying the lever:

- a colouring difference: read the node line's priority and order, then prio.py's per-block breakdown. Numbers don't
  enter it;
- an x87 home or spill: there are no float ranges in the colour log, and the field symbols are still in the commute
  lines. Numbers don't enter it either;
- only a commute line whose operands are address temporaries, ranked by number mod 4, is the lever's.

A probe sweep (1 to 8 nested pairs ahead of the read, with the log checked to show the temporaries moved) settles it in
one batch.
