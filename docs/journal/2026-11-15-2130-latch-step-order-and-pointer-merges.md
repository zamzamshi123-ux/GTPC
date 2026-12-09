# 2026-11-15: the order of cl 13's latch steps, and when same-size addresses merge (latch)

**Question.** #2682 left two things open in cl 13's loop optimiser: what orders the walking pointers' steps at the
latch, and when two same-size addresses share one pointer or stay apart. Then apply the answer to
`CSkidmarks::Render` (720640, 5 bytes, the order of three steps) and `CGrassRenderer::DrawTriPlants` (5dad00, three
unmerged same-stride pointers and an index counting up).

**Method.** A hook on C2's pairing routine (10742b27) at its `types_compatible` call prints every candidate pair with
the fields it compares (stride operand, defining operation, block, the C824 set, the +21h&10h flag, use counts) and
both test results, and a second hook on sr_new_induction_temp (10794af4) prints each merge with its survivor. The
latch order is read from the logging compiler's `sched node` lines, which list each region's instructions before
scheduling. The hook leaves the objects byte-identical. Kit and notes: `/home/owner/.cache/gtasa-pc/ida/latch/`.

**Rule.** In docs/symptoms/2026-11-15-2130-cl-13-latch-step-order-and-walking-pointer-merges.md. The steps follow the
stride temporaries' numbers, high to low, and the numbers follow each stride's last address computation in the body,
so the stride whose last address comes latest steps last. A named pointer local counts where it's defined. Merging
needs the same stride temporary (plus types, operation, block, and not both flagged); the one with more uses survives.

**Experiments.** Tiny cases in the worktree's `build/lt/` (not committed), logging compiler, `steps.py`:

| case | predicted | got |
|---|---|---|
| 12/20/36-byte arrays, 6 parameter orders x 6 use orders (t2) | steps follow the use order | all 36 |
| `a; b; a; c` and `b; a; c; b` (k3, k4) | b, a, c and a, c, b (last uses) | same; the hook shows a's / b's two candidates merged |
| `f(&a[i], &b[i], &c[i])` and reversed (k8, k9) | c, b, a and a, b, c | same |
| `a[i] = b[i]`, `b[i] = a[i]` (c1, c2) | b, a and a, b | same |
| `A *pa = &a[i]; pa->v[0]; b[i]; pa->v[1]` (c9) against `a[i].v[0]; b[i]; a[i].v[1]` (c11) | a, b against b, a | same |
| Render's loop with one vertex, the second through `vert`, or both written out (s1-s3) | SidesX, vertex, aPoints for the first two; SidesX, aPoints, vertex for the third | same (s1 also unrolls) |

**Drafts.** Neither matched; both comments record the exact requirement.

- 720640: Android's `&m_3d[Point * 2 + 1]` puts the vertex stride's last address in the final `RwIm3DVertexSetV`, after
  the second `RwIm3DVertexSetPos`'s `aPoints` reads, so the vertex steps last (ours). The original's order needs the
  second vertex's address computed before those reads. A second pointer local does that, but like `vert + 1` it makes
  the unroller copy the loop four times (1184 bytes off).
- 5dad00: the hook shows our three candidates sharing one stride temporary, none in C824 and all carrying the
  +21h&10h flag, so they merge. The original needs them refused, and its counter re-reads numTriPlants from its slot
  on every trip, which #2682's rule ties to a limit C2 can't prove invariant. Android's text has neither.

**Next.** What makes the unroller fire (loop_unroll 1074650f) once the second vertex is a pointer, and what C824 and
the +21h&10h flag hold (set up in 10734d48), which are the only refusals left for DrawTriPlants.
