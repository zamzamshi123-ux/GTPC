# 2026-11-16: rw80, rxD3D9SubmitNode's vertices pieces in VC6's colour log

**Done:** compared VC6's colour and spill logs (vc6spill's sphook) of the `rxD3D9SubmitNode` (80e270) draft against
#2847's two better variants (a volatile `src++`, 111 lines off, and the large path's textured loop as a `for`, 99), and
read VC6's piece builder in C2 (vc6split_MakePieces 107448ef, with its masks from 1074449e and 10744725). Notes only:
the draft is still 226 / 448 against rwcore.lib's object.

- The first colouring pass is the same in all three. vertices' whole web is dropped when indices takes ebp.
- What differs is the pieces made from it. In the draft, the entry def shares a piece with the unindexed path's and the
  fallbacks' reads, and that piece takes ebx ahead of the zero. In both variants the entry def is in no piece, which
  gives the SDK's entry, but the small path's loop reads get esi pieces, where the SDK object keeps primCount.
- The piece builder works on the CFG: a block joins a piece when the value is in a register on some path in and is
  read later on some path out. The `for` variant's effect comes from its guard block alone. The same walking-pointer
  loop under `for (i = 0; i < numVertices; i++)` is 99, and every spelling whose guard VC6 folds (count-down for,
  `while (i-- > 0)`, `if (i)` round the do-while) is 226. The SDK object has no guard there.
- Declaring src and i in each arm, or a static copy helper (it inlines to the same), gives 216 / 82: the masked count
  drops but the entry stays the draft's. Renamed or per-arm copies of vertices, a negated or split useTexCoords test,
  and other increment orders give 226 or worse.

**Learned:**

- VC6 folds a loop guard that a dominating test decides, except a counting-up `for`'s
  (docs/symptoms/2026-11-16-1452-*).
- Requirement for 80e270, written into the draft: the SDK's CFG must cut vertices' entry def off its later reads (as
  the guard's edge does) while the small path's loop reads stay without a piece, so that the indexed primCount piece
  takes esi.
- Kit: the worktree's build/rw80/ (cut.py, sc.sh: the cut-copy compile and score, ~2 s per variant; pb.py lists a
  range's pieces per block from a colour log; gen*.py are the variant generators). IDA notes: ida/rw80/NOTES.md.
