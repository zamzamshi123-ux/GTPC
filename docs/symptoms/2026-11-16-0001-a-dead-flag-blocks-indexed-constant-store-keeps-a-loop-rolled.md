# A dead flag block's indexed constant store keeps a loop rolled

Family: loops

**Symptom:** the source form a loop needs (here, an address computed early through a pointer instead of by index)
makes cl 13 unroll the loop four times: the function grows by a thousand bytes or so.

**Seen:** in `CSkidmarks::Render` (720640) the original's latch steps (SidesX, vertex, aPoints) need the second vertex's
address computed before the second SetPos. With Android's `&m_3d[Point * 2 + 1]` in each setter the steps come out
SidesX, aPoints, vertex (5 bytes). Each pointer form (`vert + 1`, `&vert[1]`, a second pointer local) gave the original's
steps, but the loop was unrolled (1184-1191 bytes). The unroller keeps a loop rolled when it stores a constant through an
address computed straight from the counter (2026-11-15-2159), and a dead block's store counts:

```cpp
                {
                    bool bDebug = false;
                    if (bDebug)
                    {
                        RwIm3DVertexSetU(&TempVertexBuffer.m_3d[Point * 2 + 1], 1.0f);
                        RwIm3DVertexSetU(&TempVertexBuffer.m_3d[Point * 2], 0.0f);
                    }
                }
```

The block is folded away later and emits no code. With `vert + 1`, the dead block left 36 bytes (a store scheduled
elsewhere). With a second pointer local `vert2 = &m_3d[Point * 2 + 1]`, one dead store left 4 bytes: the first x sum's
loads, whose pointer temporaries both rank `c008` in the commute log. The second dead store turned that sum round too,
and the function matched (FAKEMATCH #2732). A dead store whose value reads SidesX, SidesY or aPoints brought the
unrolling back. Where the block sits in the body changed nothing.

**Try:** when the form a loop needs gets it unrolled, add a dead `bool bDebug = false; if (bDebug)` store of a
constant through a counter-indexed address inside the loop. Tag it.
