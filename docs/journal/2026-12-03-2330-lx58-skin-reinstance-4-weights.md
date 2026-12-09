# 2026-12-03: the skin pipeline's reinstance keeps a 4-weight geometry's skin bytes (#4848, lx58)

**Bug, confirmed in the code.** `openglSkinAllInOneAtomicInstanceCB` (port/linux/renderer/RWMBR/SDK/plugin/skin2/mbr/
skinmbr.cpp, Android's text, which matches libGTASA) has a reinstance branch that never sets `skin4Weights` and writes
the skin bytes at `vertexStride - 8` in the 3-weight layout: three byte weights and a pad, then four byte indices. A
4-weight array (`maxWeights == 4` and some `w3 >= 0.07`) has four 16-bit weights and then the indices, 12 bytes. On
reinstance, its w2/w3 (bytes 4..7 of the skin block) were overwritten with byte weights, and the indices landed in the
right place by chance. A second fault: the array is stored for the GPU (`emu_ArraysStore(GL_FALSE, GL_TRUE)`), and
ImplArrays.cpp frees its CPU copy once it is uploaded. Nothing in the port calls `emu_ArraysShareResource`, so every
GPU array is uploaded at once. On reinstance, `emu_ArraysLock` therefore returns NULL and the writes go through it: the
port would crash, not draw garbage. Even with the copy present, `emu_ArraysUnlock` doesn't upload again.

**The trigger: none in play.** The branch runs only when an instanced skinned geometry is locked
(`lockedSinceLastInst`) and its mesh's serial number is unchanged. `RpGeometryLock` with `rpGEOMETRYLOCKPOLYGONS`
(part of `rpGEOMETRYLOCKALL`) destroys the mesh, and `RpGeometryUnlock` builds a new one with a new serial number. The
node then frees the resource entry and instances the geometry from scratch (nodeOpenGLAtomicAllInOne.cpp). The game's
locks:
- ClothesBuilder's three blends/copies: `LOCKALL`, so a new mesh.
- handy.cpp's TL/TS conversions: `LOCKALL`.
- PlantsMgr: `LOCKALL`, on its own unskinned geometry.
- CustomBuildingDNPipeline's `UpdateAtomicPrelitColours`: `LOCKPRELIGHT`, on building atomics with day/night colours,
  never on skinned peds.
- `RpGeometryTransform`: not called by the game.
- `GeometryAnnihilate`: on destruction.
- Nothing in CVisibilityPlugins, the ped fade (material alpha), damage or the peds locks a geometry.

So the bug is latent, and it isn't Ryder's fade at the end of Home Invasion. Had it run, the game would have crashed
on the NULL lock.

**Fix.** For a GPU-skinned geometry (`UseSkinning`), the reinstance deletes the array and goes down the full instance
path: the same layout decision, a fresh upload, stored for the GPU again. nodeOpenGLAtomicAllInOne.cpp's default
instance callback does the same on reinstance. The CPU-skinned case (more bones than `RQMaxBones`, stored CPU-side, no
skin bytes) keeps the lock and unlock.

**Test.** `port/linux/tests/skin_reinstance.cpp` (ctest `skin_reinstance`) links skinmbr.cpp as it is, with its calls
stubbed. It locks (vertices, then prelight) and reinstances a 4-weight and a 3-weight skinned geometry, and checks that
the array drawn afterwards has the same bytes and is still GPU-side. The stub arrays keep their CPU copy reachable, so
the layout fault shows as bytes. Unfixed, both 4-weight runs fail at bytes 16..19 of every vertex (w2/w3, e.g. vertex 0
`33 33 99 19 -> 71 55 38 00`). Fixed, the test passes; the i386 SDL2/GL ES 2 build links, and ctest passes 2/2.

Android: filed as Almamu/gtasa-android-matching#2906 (original libGTASA bug, latent there too).

**Next:** #4848's half-drawn new peds and Ryder's fade remain unexplained: they need the user's screenshot or
recording and a GL-or-Vulkan check, as the issue says.
