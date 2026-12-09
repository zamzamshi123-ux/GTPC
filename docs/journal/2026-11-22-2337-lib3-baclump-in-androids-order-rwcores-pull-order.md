# 2026-11-22: #3752 (lib3) baclump.c in Android's order: rwcore's pull order under LINK 7.0

**Done:** src/RenderWare/world/baclump.c defines its functions in Android's baclump.cpp order (libGTASA's DWARF lines
agree: the statics from line 218, then the rest from 1450), with its types at their decl_lines' place, ahead of the
TKLists, and baframe.h with the other includes. rpClumpGlobals moves to baclump.h, where libGTASA's DWARF declares it
(decl_lines 110-111); the other four types stay in the file, which the DWARF says they're declared in (baclump.cpp,
110-140), though Android's header has them. Its object now emits its functions exactly as the RW 3.6 SDK's
baclump.obj and the original (749120-74bf40) have them, and asks for its undefined names in the SDK object's order, so
LINK pulls rwcore's bapipe, baresour, batkreg, baerr, batkbin and babincam in the original's order. DestroyClumpLight
and DestroyClumpCamera sit three functions above Android's place, tagged FAKEMATCH (#3856): at Android's,
RpClumpClone's two reloads swap. No byte of the build changes; every gate passed.

`link7.py --compare`, before (origin/main e157a57f5) / after:
- all library members' code: 402 in the original, 401 pulled, 396 in its order / 399;
- RENDERWARE: 96 of 96, 93 in order / 96;
- objects whose .text symbols are laid out as the original's: 656 / 657 of 879;
- cl's objects whose own functions come out in another order: 148 of 470, 879 functions out of place / 147, 844.

**Learned:**
- VC6 doesn't emit a static where it's defined: it holds it back until a function that needs it out of line is
  compiled and emits it after that one. So a RenderWare file in Android's order (statics first) gives the SDK object's
  order, and the statics' own order doesn't show in the object
  ([symptom](../symptoms/2026-11-22-2336-vc6-emits-a-static-after-its-first-out-of-line-user-so-androids-order-gives-the-sdk-objects.md)).
- It does move the symbol numbers, which RpClumpClone's reload order follows (bucket mod 64): `il-dump.py --grep`
  sweeps a static's place in seconds, and try-func confirms the candidates.

**Next:** the rest of #3752 (LIBCMT's stricmp, DINPUT8's measurement, rwcore given twice) in lib3's other pull request.
