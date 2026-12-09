# Android's "needed here" redeclaration at its own place is a backed count payment, and between two keys it moves only the later ones

Family: tools

**Symptom:** a header move into a count-fragile unit (Camera.cpp) is short of a few symbols on one key but not
another, and every include order either breaks a second fragile function or is unbacked. In hdr's #4131, Camera.h's
new `gbCineyCamProcessedOnFrame` (Android's Camera.h:1072) is +1 on gHandShaker only, and the set needed +2 on gHCM and
persistantLampPostPosBirdy without moving gHandShaker.

**Try:** look in Android's `.cpp` for its stop-gap redeclarations. Android's text marks some with `// (needed here:
these have no declaration in the headers Camera.cpp includes yet)`. Android's Camera.cpp:4016-4018 redeclares
`int32 ConvertPedNode2BoneTag(int32 nPedNode);` and `TestMatrix` directly ahead of
`CCam::Process_1rstPersonPedOnPC` (Android's 4020), and `git log -L` dates it to Android's first draft of the file
(#756, 2026-10-30).

- **It is backed.** It is Android's own text at Android's place, a declaration that Android has and ours lacked, which
  the "keep paying" ruling accepts (aud60's audit). On PC it is redundant (AnimManagerData.h:52 declares the function
  too), but a redundant declaration is readable. Ours is at Camera.cpp:5822, directly ahead of the same function.
- **It pays again.** A function redeclared in a `.cpp` costs 1 plus 1 per parameter, as a first declaration does
  ([11-22-1158](2026-11-22-1158-what-each-declaration-costs-in-symbol-numbers-measured-so-cwpredict-counts-classes-enumerators-and-redeclarations-right.md)).
  `ConvertPedNode2BoneTag(int32)` is 2.
- **Its place splits the payment.** Between two keys' definitions it moves only the keys after it. Here it sits after
  gHandShaker and ahead of gHCM, so it is 0/+2/+2 on gHandShaker/gHCM/persistantLampPostPosBirdy (il-dump, alone),
  which is the split the set needed. With Camera.h's +1/0/0, Globals.h's +3/+2/+2 and CustomPipelinesCommon.h's -8 in
  every unit, it left only PedGroup and Stats to pay by include order (fxSystem.h ahead of TaskBasic.h, and
  StatsDisplayList.h after RadioStations.h, both Android's own includes moved).

A redeclaration that isn't Android's (or the DWARF's) at that place is still an unbacked count key
([11-22-0402](2026-11-22-0402-an-extern-that-only-gives-a-global-its-symbol-number-early-is-an-unbacked-count-key-so-check-cwbases-decl-site-and-removing-it-is-a-fix.md)),
so check Android's text and its date first. Since #4131 (and still after ord9's #4135), gHCM is at 8, one above
51a740's floor of 7: a later net -2 in Camera.cpp's own stream ahead of gHCM has to be paid again.

**Issues:** #4061 (part of hdr's payment for its moves, which resolved four of its sites).
