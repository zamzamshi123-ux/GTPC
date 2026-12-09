# Stencil shadows, part 3

## Done

- The two shadow-volume builders in `src/Game/Renderer/StencilShadows.cpp` are drafts, written from the asm (#300):
  - `sub_70fae0` (a vehicle's shadow, extruded 40 for planes and helis and 5 otherwise, from a bike's lean matrix
    for a bike). It has the original's instructions, 0x83c bytes against 0x830. Its frame is 12 bytes bigger, and
    one `+= 3` uses `edi` where the original uses `eax`.
  - `someShittyCrash_afterCarBlownUp` (710310, the same for a building or an object, extruded 60). It's 0x7fd bytes
    against 0x7e0, with `pEntity` in `ebp` where the original has `ebx`.
  - Their static edge toggle `sub_70fa70`, which matches, but is compiled only with a caller, and both callers are drafts.
- `pStencilShadowVertices` is `pStencilShadowEdges`, an array of `CStencilShadowEdge` (two `UInt16` vertex numbers).
- Both builders return `bool`. Their alias rows went from `YAX` to `YA_N`.

## Learned

- [A new member in a shared class moves another file's registers](../decompiling.md#classes-vtables-and-exception-handling-classes):
  `CVector::FromCross` stays in asm (70f890), and the drafts use a file-local helper.
- [A product written out in each sum](../decompiling.md#floats-floats).
- The early `return false` came out inline after the check (`xor al, al / jmp`) only as two `if`s, the null check and
  then the count.
- The vertex stores wanted a pointer walked through them (`*pVertices++ = ...`). Indexing reloads the count and
  pointer for every store.
- With a local `int` as its bound, cl unrolls the edge loop four times. With the `UInt16` edge count (its address goes
  to `sub_70fa70`) it doesn't.
- Declaring `pPointsIn`/`pPointsOut` after `numPoints`, and the world copies ahead of the cross product, put the loads
  in the original's order.

## Left

- The two drafts' stack slots and registers, and `sub_710d50`'s store order.
