# cl 13's latch: the order of the pointer steps, and which same-size addresses share a pointer

Folded into docs/decompiling.md#loops on 2026-11-15.

Family: loops

**Symptom:** a loop matches but for the order of its walking pointers' steps at the end (`add esi, 4; add edx, 0Ch;
add eax, 48h` against `add esi, 4; add eax, 48h; add edx, 0Ch`), often with one store moved to the other side of a
step (`[eax+24h]` against `[eax-24h]`); or the original walks two or three pointers with the same stride where ours
walks one.

**Rule (read in C2 13.00.9466 with a hook on the pairing routine, then checked on tiny cases):**

- The steps come out in the order of each STRIDE's LAST address computation in the loop body. All addresses made
  from one counter with one element size share a stride temporary (`i * size`); the stride whose last address is
  computed latest steps last. Within a statement the right-hand side comes before the store's own address, and call
  arguments count right to left (they're pushed that way). A named pointer local (`T *p = &a[i]`) counts only where
  it's DEFINED: stores through it later don't move its stride.
- A counter that is kept steps first (`inc`); a down-counter made from a variable limit steps last (`dec`).
- Same-size addresses are merged into one pointer by C2's pairing routine (10742b27) when both candidates have the
  same stride temporary, compatible types, the same defining operation and block, and are not both in its "C824"
  symbol set or both without its +21h&10h flag. The candidate with more uses survives (on a tie, the later one in its
  list), and the other's uses become the survivor plus a constant. In every tiny case, refusals came only from
  different strides; ours and the original's same-stride addresses in an Android-shaped source always merge.

Examples (logging compiler, `sched node` order before scheduling):

| loop body | steps |
|---|---|
| `a[i]=; b[i]=; c[i]=` (12, 20, 36 bytes), any parameter order | a, b, c (all 6 use orders follow the uses) |
| `a[i].v[1]=; b[i]=; a[i].v[2]=; c[i]=` | b, a, c |
| `b[i]=; a[i]=; c[i]=; b[i].v[2]=` | a, c, b |
| `a[i] = b[i]` / `b[i] = a[i]` | b, a / a, b |
| `f(&a[i], &b[i], &c[i])` | c, b, a |
| `A *pa = &a[i]; pa->v[0]=; b[i]=; pa->v[1]=` | a, b (pa counts at its definition) |
| `a[i].v[0]=; b[i]=; a[i].v[1]=` | b, a |

This corrects #2682's "use order doesn't change the step order": it does, through each stride's last address.

**Try:** to move a stride's step earlier, make its last address computation come earlier: take a pointer to the
element before the statements that read the other arrays, and write through that pointer. To move it later, write
the element's address out in full in the last statement. Check with `steps.py` (below) on the logging compiler's log,
which prints each latch's steps in emitted order.

**Tools:** `/home/owner/.cache/gtasa-pc/ida/latch/kit/` holds `ivhook.py <wt> install|restore` (prints an `ivpair`
line per candidate pair with every field the pairing compares, and an `ivrw` line per merge with the survivor first),
`steps.py <log>` and `lc.sh`. Restore the logging C2 after a hooked run, and run hooked compiles one at a time.

**Applied:** `CSkidmarks::Render` (720640) needs its second vertex's address computed before the second
`RwIm3DVertexSetPos` reads `aPoints`. Every form that does that (`vert + 1`, `&vert[1]`, a second pointer local) makes
the unroller copy the loop four times (about 1190 bytes off), and Android's `&m_3d[Point * 2 + 1]` keeps our order
(5 bytes). `CGrassRenderer::DrawTriPlants` (5dad00) has three same-stride candidates with one stride temporary, none
in C824 and all carrying the flag, so they merge as the rule says; the original's three pointers and its kept counter
(whose limit is re-read from the parameter's slot on every trip) need a refusal and a limit C2 can't prove invariant,
which nothing in Android's text gives.
