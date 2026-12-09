# A macro's cast is one symbol from its site on, so it reaches only the fragile functions after it

Family: locals

**Symptom:** Camera.cpp's unit (count-fragile, docs/decompiling.md#count-fragile-functions) has backed sites to convert
to a macro whose expansion casts, and header items to land, and each cast looks like a small weight to balance the
header items with.

**Try:** count where each site is against the fragile functions. `CLEAR_REFERENCE(p)` casts `(CEntity **)&(p)`, and
il-dump gave each site +1 from the site on in Camera.cpp's unit (cam, #3449). cam landed 24 sites as one combination
with ModelIds.h, BIG_MESSAGE_WASTED/4 in messages.h and eFiringTasks in TaskAttack.h: with ModelIds.h beside
ModelIndices.h, Camera's fragile functions kept their bytes at almost every count of converted sites (every prefix of
the 24 measured), where with ModelIds.h after the other includes 51b850 moved at 0 to 8 and 23 to 24 sites.
cam2 (#3459) then landed CamControl's three one-line sites (libGTASA rows 10271:3, 10689:6, 10820:5, test and call on
one row at the statement's column):

```diff
-         if (Cams[ActiveCam].CamTargetEntity) Cams[ActiveCam].CamTargetEntity->CleanUpOldReference(&Cams[ActiveCam].CamTargetEntity);
+         CLEAR_REFERENCE(Cams[ActiveCam].CamTargetEntity);
```

CamControl comes after 518500, 51a740 and 51b850 in the file, so every mask of the three (0 to 7 sites) kept Camera's
unit, and for the same reason they can't pay for anything. Every header item cam2 tried (AE_SOUND_*, the skidmark
states, BIG_MESSAGE_5..7, MIRROR_FLAGS_*, the vehicle light enum, eAudioOutputModes, SWIRLS_*) moved some fragile
function, and Camera.cpp's head had no local copy of a header item to take out, so on that main Camera's unit kept its
bytes only with no header addition (#3507 later paid for them with declarations).

cam2 left two more `CleanUpOldReference` sites (Camera.cpp 11236 and 12909) as written: each tests a pointer the
enclosing block has just found NULL, so the call is dead, libGTASA has no row for it (8994:3 and 10840:6 are the
REGISTER rows only), and nothing shows the form. A macro that opens a brace scope also renumbers the function's later
statics (StartTransition's `?EF@` to `?EG@`), as in [11-16-2352](2026-11-16-2352-a-new-block-renumbers-a-functions-static-locals-and-only-the-full-link-sees-it.md).

An unused local the DWARF declares works the same way: it costs a symbol from its function on (a plain `int d;` is one
in C1's serial, [11-20-0044](2026-11-20-0044-what-a-pads-unused-local-costs-and-which-zero-code-constructs-cost-the-same.md)),
so the function it goes in can keep its bytes while a later one in the file moves. dwt2 (#3522, on #1640) added the
DWARF's second, unused `float orien[3];` to CAutomobile::ProcessSwingingDoor's outer block (6a9d70): that function still
matched, but CAutomobile::PreRender (6aab50), further down Automobile.cpp, then differed, so it didn't land. Run
try-func on the whole file, not the function, after adding one. dwt2's unused DWARF locals (`fTurnMass` x3 in
Physical.cpp, `Temp`, `ppAtomicData`, `fSideForce` in Automobile.cpp) cost nothing in 9 of
the 10 functions it tried them in.
