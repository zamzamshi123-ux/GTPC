# 2026-11-14: solo12, the pre-2026-11-12 FAKEMATCH tags solo9 didn't reach

**Done.** Same method as solo9 (2026-11-14-0130 and -0147): the original's DWARF and line table with columns in
libGTASA.so, with candidate lines compiled under r15c clang where the columns were in doubt. For the pipelines I used the
SDK's own instance code.

| Tag | Function | What it came to |
|---|---|---|
| #687 | CustomBuildingPipeline.cpp, CustomCarEnvMapPipeline.cpp | Fixed. The byte read of the pass configuration is now Android's `matPassMask` and `bool`, and the two instance callbacks' size local is the SDK's `vbSize` (nodeD3D9WorldSectorAllInOne.c works it out ahead of `managed` too). That's what #2276 settled for CustomBuildingDNPipeline.cpp's copies (#800). Items 1 and 3 were done before. Closed. |
| #1803 | `CQuadTreeNode::GetAllMatching`/`ForAllMatching` by point (552930, 5529f0) | Untagged. The original's DWARF declares `p_LinkNode` with `GetHeadPtr` inlined on its line (144, 220), and its line table has the loop test and `GetNextPtr` on lines of their own (146/150, 222/225). So it's a `while`, with the head in the declaration, and that matches. skidmarks.cpp stays: there the original's first search has its increment and compare on the `for` line (598:12, :32). The second search's `for` with the status test in its condition (704:47 is on the `for` line) is 0x5bd bytes against 0x590. osw.cpp and replay.cpp have no Android source. Open. |
| #983 | `CTaskComplexLeaveCar::CreateNextSubTask` (6419f0) | Narrowed. Line 5072 holds the RF case's seat load (:39), its flag (:73) and the branch (:20). The condition starts at column 20, too far left for `bPassengerBlocking = ...` after 12 tabs (r15c clang with the original's 11-tab `switch(` at 5045:12). So each case is an `if`, as ours is, not Android's bool expression. The DWARF also has Android's `pPassenger` (5043, no location), which our source doesn't use. Whether the door is set in an `else` can't be read: its moves have line 0. The comment now says the `if` is the original's, and the tag stays on the `else`. Open. |
| #877 | `CBoat::PreRender`'s propeller loop | Stays. clang unrolled the loop (the body's rows at 378-398 appear twice), so there are no rows for the test or the steps, and there are 16 lines between the body's end (398) and the next `if` (415). Nothing shows the loop's form. Commented. |
| #1233 | `ComputePedCollisionWithPlayerResponse` (4be7d0) | Stays. The original's last rows are the evasive step at 2325 and the epilogue at 2369:1, so it had about 40 lines after the last step that clang dropped as dead. That fits the tag's reading, but the rows don't show what they were. Commented. |
| #795 | `CClothesBuilder::BlendTextures`' clamp | Stays. The ARM original has no clamp at all: line 2237 converts `(destColour.red * r1 + srcColour.red * r2)` to an unsigned int (the conversion at :28) and stores it. Its columns fit a cast of 8 characters such as `(uint32)` ahead of the bracket, so the PC clamp can't be read from it. ConstructTextures' DWARF (the mobile version, a different body) has `legsTxdIndex`, `faceTxdIndex` and `feetTxdIndex`. Commented. |
| #1032 | `_rwD3D9LightsEnable`'s do-while | Stays. In the same function the enable loop is written `if (NumLightsToEnable) { for ... }`, and VC6 keeps both tests there (`test ecx, ecx; je`, then `xor esi, esi; test ecx, ecx; jbe`). The disable loop has only the `je`, ahead of a `push ebx` that only that loop uses, so it wasn't written that way: `if` with a `for` inside is 0x115 bytes against 0x110. Commented. |
| #1162 | `CVehicle::SpecialEntityCalcCollisionSteps` (6d0e90) | Stays. The original's DWARF has `CPhysical::GetMatrix` inlined at line 1137, the forward vector's dot product. So the original used `GetMatrix()` at that site at least (fm10 found 8 bytes with GetMatrix() there alone). Commented. |
| #1208 | `CPlayerPed::ProcessControl`'s move-state block | Stays. The ARM original's rows (switch at 877, calls at 881, 884, 887) fit Android's text. The PC block tests 6 a second time, which isn't in Android's version, so its rows say nothing about PC's form. |
| #1622, #1062, #811, #1038, #775 | | No Android source for the code concerned (the mobile HUD, replay.cpp), or nothing in the DWARF: the only arrow accessor is `GetLeftArrow`, and the 0x429 test is optimised out on ARM. Left. |
| #529, #533, #438, #457, #459, #821, #967, #993, #837, #1772 | RenderWare | Read the issues and their VC6 retries. Nothing new tried: each has been retried under VC6 with the SDK object, most more than once. |

**Android differs.** In #1803 the original's point searches are `while` loops with the head in the declaration, where
Android's text has `for`s. In #983 the original tests the seat and flag in an `if` where Android's text has a bool
expression.

**Next.** The QuadTree rect versions are `while`s in the original too (GetAllMatching(rect) has GetHeadPtr inlined at
its declaration line, 96). Ours are `for`s that match, and could take the original's form.
