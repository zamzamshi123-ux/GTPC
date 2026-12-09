# A live constant store through a counter-indexed address keeps a loop rolled as a dead one's did, and its position sets the latch steps, but it still steers

Family: loops

**Symptom:** a loop stays rolled only because of a dead `bool bDebug = false; if (bDebug) { ... }` block that stores a
constant through an address computed from the counter
([11-16-0001](2026-11-16-0001-a-dead-flag-blocks-indexed-constant-store-keeps-a-loop-rolled.md),
[11-15-2159](2026-11-15-2159-cl-13-unrolls-a-loop-unless-it-stores-a-constant-through-an-indexed-address.md)). Without
the block, cl 13 copies the loop four times. Under the 2026-11-24 ruling dead code that only steers stays tagged, so you
look for live code that does the block's job.

**Try:** turn one of the loop's own constant stores into that store. In `CSkidmarks::Render` (720640) c2t (#4092)
wrote the first vertex's U by index, `RwIm3DVertexSetU(&TempVertexBuffer.m_3d[Point * 2], 0.0f);`, with the vertex's
other setters through `vert` (skidmarks.cpp:208-219). It's a live store, and it keeps the loop rolled with the same
bytes. Unlike the dead block, where the store sits matters. It also decides the latch's steps and the first x sum's
operand order, so try every statement position (whole-file try-func on d759925c4):

- after V, as landed: matches;
- before V, its usual place: 0x2f4 bytes for 0x2f0;
- the whole first vertex by index: differs in all 24 setter orders;
- the second vertex's U by index instead, which is Android's form: 30-44 bytes off in the latch in all 24 orders of its
  setters. Two float brackets ahead of the loop (`(1.0f - cbrGetDayNightBalanceParam())`,
  `(dayNightLightingMult * 0.6f) + 0.4f`) fix its x sum, by flipping a pointer-temporary tie inside the loop, but not
  its latch.

A live store isn't readable just because it's live, though. aud49 (#4096) put the tag back as `FAKEMATCH (#2732)`
(skidmarks.cpp:215-219) and reopened #2732, and its rule is that a live store whose address form and position exist only
for cl's unroller is still steering. Here one vertex goes through `vert` for RGBA, Pos and V and by index for U alone.
Android never mixes the two on one vertex: it sets the first wholly through `vert` and the second wholly by index
(Android's skidmarks.cpp:173-189), and the DWARF has one `vert`. A reader would fold the store back into `vert`, which
breaks the match, so it's a form a reader can't follow without the comment. So use such a store to remove a dead block,
and keep it tagged unless the mixed addressing has some other reason to be there.

**Since #4148 (unr2, 2026-11-25):** the store and its tag are gone. The unroller's other gate, indirect loads equal to
indirect stores, keeps Render's loop rolled with every setter through the one `vert`, once the brightness test reads
`pSkidmark->NumPoints` as libGTASA's columns show
([11-25-1722](2026-11-25-1722-a-float-loop-with-as-many-indirect-loads-as-stores-stays-rolled-so-a-bound-read-through-the-pointer-can-replace-an-indexed-constant-store.md)).
The skidmarks.cpp:215-219 cite above is the pre-#4148 file. #2732 is closed.
