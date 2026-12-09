# VC6: bracket pairs ahead of a sum renumber its address temporaries, and only the count mod 4 matters

Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-14.

Family: floats

**Symptom:** a RenderWare (VC6) draft loads the other operand of a product of two member reads first, or adds a sum's
terms in another order. VC6's commute log (#2254) shows both operands as `[tv<n>+0]` reads, VC6's own address
temporaries, ranked `(n mod 4) * 4000h + 7`. A tie keeps the order VC6 made them in.

**Try:** list each operand's temporary number from the last commute line, then work out how far the later-made group
must move (mod 4) to give every product the original's order. That's the number of extra bracket pairs (paren nodes)
needed in the statements between the two groups' first uses. Each pair renumbers every temporary made after it by
one, so the earlier group stays and the later one moves. Probe with redundant brackets round a whole right-hand side
or a macro argument (1, 2, 3 pairs; 4 is the same as 0), then look for a natural form with the same count.

- `CameraBuildPerspClipPlanes` (7ee740): the SDK's `RwCameraGetNearClipPlane(camera)` is `((camera)->nearPlane)`, and in the
  loop it is one pair: 25 -> 11 bytes. With the far plane's too (2 pairs) it was 38, with 3 it was 43.
- `CameraBuildParallelViewMatrix` (7ef1f0): pos.x's dot needs pos's temporaries moved by one, and pos.z's then needs at's
  too. One more pair ahead of the first `RwV3dIncrementScaled` gives every product the original's order (33 -> 23
  bytes; the rest is scheduling).
- `MatrixMultiply` (7f12f0): matA->pos's temporaries (made in the pos rows) needed +3 against matB->up's. Three pairs
  in the at rows or the up rows, but not one pair round every row (69 bytes), matched it, along with one product bracket
  for a sum order (FAKEMATCH #2273).
