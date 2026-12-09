# Under r15c a local's stack slot follows its declaration, so a name swap needs the declarations swapped too

Family: locals

**Symptom:** libGTASA's DWARF gives two of our locals' names the other way round (one name's location list is the
other variable's), and you test the swap with an r15c splice into Android's file. Renaming the uses changes the code,
and it looks as if the DWARF's pairing doesn't reproduce.

**Try:** swap the names in the declaration as well. clang r15c picks a local's stack slot by where it's declared, not
by what its uses are called. In `CCarCtrl::GenerateOneRandomCar` (430050, lnm3 #3585), libGTASA's `DirF` has the 3D
direction's location (sp+0xd0, 31 ranges) and its `Dir` has none, the other way round from ours. Swapping only the
uses in Android's file changed the code (the slot followed the declaration position). Swapping the declaration too
gave libGTASA's 7296 bytes and both location lists, and cl gave the same bytes for it (all eleven count-fragile units,
0 failed):

```diff
-    CVector Result, Dir, SetCoors, ResultSpeed, DirF, Diff;
+    CVector Result, DirF, SetCoors, ResultSpeed, Dir, Diff;
 ...
-                    Dir = ThePaths.FindNodePointer(ToNode)->GetCoors() - ThePaths.FindNodePointer(FromNode)->GetCoors();
-                    DirF = Dir;
-                    Length2 = CMaths::Sqrt(DirF.x * DirF.x + DirF.y * DirF.y);
+                    DirF =
+                        ThePaths.FindNodePointer(ToNode)->GetCoors() - ThePaths.FindNodePointer(FromNode)->GetCoors();
+                    Dir = DirF;
+                    Length2 = CMaths::Sqrt(Dir.x * Dir.x + Dir.y * Dir.y);
```

So when a swap is tested in a splice, the declarator list is part of the swap. A rename that keeps each variable's own
declaration is byte-neutral under cl
([11-20-1050](2026-11-20-1050-a-rename-is-byte-neutral-unless-the-new-name-shadows-a-member-or-global-the-body-uses.md));
this is about which variable sits in which declarator.

**For register locals, compare where each location list starts with the defining instruction's row (rsw4, #3705).**
CTimeCycle::CalcColoursForPoint (5603d0) had `TimeInt` as the time fraction and `TimeInt2` as one minus it, as
Android's text has. In libGTASA, `TimeInt2`'s location is D10, starting at the address right after the `vdiv` on row
746, the division's row, and `TimeInt` comes later, on the stack, as `1.0f - TimeInt2`. Row 746's columns 24/26/50/52
fit `TimeInt2 = (` exactly. So the roles were swapped in the two assignments and the four calls (TimeCycle.cpp:529-530,
590-591, 748, 817), with the same bytes.
