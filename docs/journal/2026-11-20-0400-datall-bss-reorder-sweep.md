# 2026-11-20: datall, a reorder sweep over the `.bss` that data-map.py marks `order` (#2746)

**Done:** fifteen sections of `.bss`, nine of `.rdata` and nine of `.data` are placed by data-rows.py, from fifteen
files. Thirty-two asm files are gone.

**How:** the sweep is a pair of scripts in datall's scratch (reorder.py and sweep.py). For each game file whose `.bss`
is `order` in docs/data-map.md, leaving out the count-fragile units, they:
1. take bss-order.py's list of the file's own `.bss` symbols, with the original's address of each;
2. write the plain definitions again at the first one's place, sorted by that address from high to low. The precompiled
   header lays out the last defined first, and each definition keeps the comment above it;
3. keep the result only if bss-order.py then gives rising original addresses.

Out of 61 files, it fixed 9. Where only `MIN_HORIZONTAL_ACCEL` was out of place, Camera.h is now included before
anything that brings in handlingMgr.h. That also fixed those files' `.rdata` header constants (`MAX_HORIZ_MOUSE_ACCEL`)
and their `.CRT$XCU` entries.
- **Reordered:** pickups.cpp (978618-97d670, with Camera.h first), boat.cpp (c278f8), OctTree.cpp (bc12d4),
  ClumpLoad.cpp (c87ae8), AEWMADecoder.cpp (b6bad4) and CustomBuildingDNPipeline.cpp (c02c14).
- **Camera.h first:** script2.cpp, script10.cpp, script12.cpp, AEAmbienceTrackManager.cpp, AECollisionAudioEntity.cpp
  and AEWeaponAudioEntity.cpp. Their header constants are in `.bss`, `.rdata` and `.CRT$XCU`.
- **TaskBasic.cpp** (c178d8-c18bf0): `CTaskSequences::ms_taskSequence` is defined ahead of
  `CScriptedBrainTaskStore::ms_entries`. Both have constructors, and dynamically initialised ones come in the order
  they're first met.
- **Collision.cpp** (965590-965960): the file's globals were spread over the file. They're now one block after
  `loopTimer`, defined last to first. `loopTimer` is dynamically initialised, and the original has it ahead of
  `ms_colModelCache` (965600). The unread word at 9655e0 is `collisionUnreferencedWord`, under #3299.
- **clouds.cpp** (c6aa58-c6e978): these were in asm and are now defined, in Android's order: `gpCloudTex`,
  `gpMoonMask`, `CloudRotation`, `IndividualRotation`, `ms_horizonZ`, `ms_cameraRoll`, `ms_HorizonTilt`,
  `m_FrothCoors`, `m_VolumetricCloudsUsedNum` and `m_fVolumetricCloudMaxDistance`.
  - The original has one dword between `m_VolumetricCloudsUsedNum` and `ms_cameraRoll`, where Android has two
    (`ms_HorizonTilt`, `m_fFrothIntensity`). Nothing reads either, so which one PC has isn't known. The other is left
    out, and the comment says so.
  - c6aa80 is the recurring unread word before the header constants (dat3), `cloudsUnreferencedWord`.
  - The new definitions renumber `VolumetricCloudsRender`'s guard from `$S23` to `$S25` in config/data and aliases.

**data-rows.py takes a file's own section in a source with a draft** when compiling the source with its drafts
(`build.compile_source(..., nonmatching=True)`) gives the same section: same bytes, flags and relocation targets. A
draft that's only code then doesn't block its file's data. rpmatfx.c's free-list values (8e29b8) and its RCS id
(8852a8) are placed this way. rpuvanim.c's `.bss` isn't: its section isn't the original's yet.

**data-map.py:**
- the verdict uses the file's own section, the one with the most symbols, as some files list a function's static
  first;
- a `.bss` that a header inline touches says so (`header inlines touch X first (#3382)`);
- a C common found on the bytes isn't counted as placeable, as it has no section.

**Found and left:**
- **Header inlines block these:** PointLights.cpp (`InitForFrame` reads `NumLights`), tag.cpp (`GetNumTags` and
  `GetNumTagged`) and Renderer.cpp (`SetIsLoadingPriority`/`IsLoadingPriority`). They are the #3382 kind.
- **PC_GrassRenderer.cpp:** its plain globals come out in order, but the original has 8 more bytes before
  `PPTriPlantBuffer` (c02de0-c02de7).
- **IplStore.cpp and gangwars.cpp** come out in order, with gaps where the original has unread globals. Those are
  left to name.
- **ColAccel.cpp** comes out in order, but data-coverage.py doesn't find its section on the original's bytes. Its
  reorder is left out.

**Gates:** see the pull request. data-coverage.py on cc69d3052 and after: `.bss` 0xe3af7 bytes in 94 files to 0xd92f3 in 82, `.rdata` 0x175e in 79 to 0x16b6 in 70, `.data` 0x1e87 in 60 to 0x1db3 in 51.

**docs/data-map.md** is generated again on this tree, rebased on c086a52bc, so it includes #3519, #3533 and this
change. From the new tool it adds:
- the header inlines that touch each `order` file's names first, which is the #3382 blocker. streaming.cpp,
  AnimManager.cpp, PC_PlantsMgr.cpp, specialfx.cpp, shopping.cpp and Renderer.cpp are among them;
- bss-order's verdict on the file's own section.
