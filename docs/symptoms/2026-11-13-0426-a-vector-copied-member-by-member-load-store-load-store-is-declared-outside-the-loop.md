# A vector copied load, store, load, store inside a loop is a local declared outside it

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.

Family: loops

**Symptom:** in a loop's body the original copies a `CVector` through a pointer one member at a time, each store straight
after its load (`mov eax, [edx]` / `mov [esp+40h], eax` / `mov ecx, [edx+4]` / `mov [esp+44h], ecx` / `mov edx, [edx+8]`,
and only the last store after the two `push`es that follow), where the draft loads all three members first and stores
them after the pushes. Same instructions, another order, and no change from how the copy is written (initialised,
assigned, member by member, through a reference or a pointer, a cast, a constructor from three floats). The scheduler's
log (`sched node` lines) says why: in the draft the stores to the local have no `succ:` among the loads, so the loads
(memory reads, the higher `prio`) all go first; in the original each load waits for the store before it.

**Try:** declare the local ahead of the loop and assign it in the body, instead of declaring it in the body. A local
that outlives the iteration has had its address out (to the call at the end of the previous iteration), so cl makes each
later load through a pointer depend on the store to it; one declared in the body is new each time round and its stores
are free to move. `CPed::PreRenderAfterTest` (5e65a0), the rain splashes on the ped's spheres: Android has
`CVector pos = sphere->m_vecCentre;` and `RwV3d vel = {...}` in the arm; with `CVector pos; CVector vel;` ahead of the
`for` and `pos = sphere->m_vecCentre;`, `vel = playerSpeed * 50.0f;` in it, the 24 bytes that were left went (and `vel`
being assigned from a temporary, which is the frame's 12 extra bytes, is the same fact seen from the other side). In a
scratch file: `V pos; for (...) { ...; pos = q->c; pos.x += rnd(-1, 1); ...; use(&pos); }` gives load, store, load,
store; `for (...) { ...; V pos = q->c; ... }` gives the three loads first. What doesn't do it: taking the local's address
earlier in the same iteration (`V pos; use(&pos); pos = q->c;` in the body), a pointer or reference to the source, an
inline getter returning the member by reference, or the source pointer declared outside the loop. A source that's the
result of a `?:` (as `GetPosition()`'s matrix-or-placement pointer is) gives load, store pairs wherever the local is
declared, which is why the same function's `CVector pos = GetPosition();` further down already matched. Declaring the
local at the function's top instead, shared by both blocks, moved 1968 bytes: it wants the scope just outside the loop.
