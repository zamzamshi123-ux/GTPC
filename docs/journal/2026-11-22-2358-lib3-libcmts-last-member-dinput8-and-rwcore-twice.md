# 2026-11-22: #3752 (lib3) LIBCMT's last member, DINPUT8's measurement, rwcore given twice

**Done:**
- **LIBCMT's `stricmp.obj`.** The original has it between `_ctype.obj` (VehicleModelInfo's `isdigit`) and
  `memmove.obj` (UserTracks' `char_traits<char>::move`), so an object between the two asked for `__stricmp` itself.
  AnimManager.cpp is the only object there that calls a stricmp other than through CGeneral::faststricmp
  (General.h's inline, which the early objects need spelled `stricmp`). Android's GetAnimationBlock and
  GetFirstAssocGroup call `strcasecmp` directly. Both calls are `_stricmp` now, with the alias row renamed. Same bytes.
- **DINPUT8** was a measurement problem. The code of its two members, dilib5.obj and dilib4.obj, is only the static
  tables `c_rgodfDIMouse2` and `c_rgodfDIJoy2`, and LINK's map names neither, so `--compare` counted the import
  member `DINPUT8.dll` instead. LINK did pull both, in the original's order (817a00 and 817ab0, where `c_dfDIMouse2`
  and `c_dfDIJoystick2` point). `--compare` now finds such a member by its section's bytes, its relocations masked
  (`unnamed_code`), and leaves the `.dll` import members out of the members' code.
- **rwcore given twice** holds up against the exe. Given once, LINK pulls `d3d9dxttex.obj` in its second pass, in
  LIBCMT's last run between `strnicmp.obj` and `strlwr.obj` (834a20), as rwcore was already searched when rpmatfx's
  `effectPipesD3D9.obj` asked for it. The original has it at 81e720, ahead of DELAYIMP's and the C runtime's first
  members, so a library holding it was searched in the first pass after the system libraries. It wasn't a default
  library: the first of those was libcpmt, which Building.cpp names, and its members come after. docs/decompiling.md
  says so.

`link7.py --compare`, before (e157a57f5's tree with the old `--compare`) / after (9654acd10 and this branch):
- all library members' code: 402 in the original, 401 pulled, 396 in its order / 402 pulled, 399 in order (the three left are
  rwcore's, which lib3's baclump.c pull request, #3857, puts in order: not measured together);
- LIBCMT: 215 of 215, 214 in order / 215;
- DINPUT8: 2 in the original, 1 pulled (the import member), 0 in order / 2 of 2, 2 in order.

**Learned:**
- A library member whose code section has no public name (only static data) has no line in LINK's map and looks
  unpulled ([symptom](../symptoms/2026-11-22-2351-a-library-member-whose-code-is-only-static-data-has-no-line-in-links-map-and-looks-unpulled.md)).
- LIBCMT's order says which object called `_stricmp` directly: the only one between `_ctype` and `memmove` that calls it
  outside faststricmp, as Android's text has it
  ([symptom](../symptoms/2026-11-22-2106-libcmts-pull-order-says-which-crt-names-the-game-spelled-the-old-way-and-that-libcpmt-came-first.md)).

**Next:** with #3857, every library member LINK pulls should come in the original's order. What's left of #3752 is that
rwcore's second search can't say which library it was.
