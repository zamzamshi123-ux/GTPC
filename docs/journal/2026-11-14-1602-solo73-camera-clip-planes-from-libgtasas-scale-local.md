# 2026-11-14: solo73, CameraBuildPerspClipPlanes from libGTASA's scale local

**Done**
- `CameraBuildPerspClipPlanes` (7ee740, bacamera.c) matches. It was 3 off (5 instructions in plane 3's dot product).
  libGTASA's DWARF for its copy inlined in CameraSync lists a `scale` local with no location, and its line table
  loads viewOffset.x at 252:33, the column of `x` in `scale = -camera->viewOffset.x;`. With that statement in place of
  the draft's probe bracket `(-camera->viewOffset.x)`, and the DWARF's declarations and names (frustumVerts, target),
  it matches under VC6.
- What's left that the evidence doesn't decide: the near plane is read through the SDK's RwCameraGetNearClipPlane and
  the far one directly (camera->nearPlane is 9 off, both getters 8). Tagged FAKEMATCH #2486.
- `TriStripStripTris` (759790): libGTASA has it inlined into TriStripMeshGenerate, and its rows show the same
  statements as the draft (the edge tests on two lines each, the attempts, the two TriStripFollow arms). What's left
  is VC6's allocator (currentAttempt and bestOffset sharing a slot, a zero in ecx). `bestSize = 0` ahead of the `?:`
  is the same. Not changed.

**Learned**
- A bracket that helps a RenderWare draft can be a float local the original had, which clang dropped, so the DWARF
  lists it `[abstract only]`, and the load's column gives the statement (docs/symptoms/2026-11-14-1602-*).

**Next**
- Search the other RenderWare drafts that have probe brackets for `[abstract only]` float locals in libGTASA's DWARF.
