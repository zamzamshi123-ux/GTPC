# 2026-11-24: symptoms from the Placeable inline definition lines, the RenderWare platform-header homes and the split-object leads (doc48)

**Done:** I wrote up our passes merged since doc47's #4104, and two audits that opened no PR:

- merged PRs: rwh #4105 (RenderWare declarations to their DWARF and Android homes), ordy #4106 (#3750:
  CPlaceable::SetOrientation after the class) and aud53 #4107 (the audit of #4101 and #4103: AudioEngine.cpp's include
  comment);
- the rest of ordz #4101, whose include rule doc47 already had: the 65-unit search and the separate-object leads;
- no PR: aud54 (the audit of #4105: right, three nits) and aud55 (the audit of #4106: right, one older comment wrong
  in Placeable.h, which sits in another agent's #3750 claim).

Almamu's own passes aren't documented here. The branch started on main aabfbd74d (#4107 in) and took main 27d2206eb
(ordf's #4108) before the checks. Every line of ours I cite was read on that tree, and the libGTASA lines are marked as
libGTASA's. #4108 is only mentioned (its count and rooms), for the next pass to write up. I re-checked the DWARF lines
for CPlaceable and CMatrix (`DW_AT_specification` DIEs, with aud55's parser) and for MatFXDualData and rwPathCallBack,
and Android's include lines for badevice.cpp, font.cpp, AudioEngine.cpp and skin.h.

New files (`2026-11-24-2250-`):

- **DWARF definition lines (order):** a specification DIE with a `decl_line` is an inline defined after the class at
  that line, and one with none was in the class. CPlaceable's table, CMatrix's Translate/Scale/`operator*=`, the
  QuadBike PreRender lead, and aud55's two comment findings.
- **the cost of moving a body out (order):** 1 plus one per parameter in every reader (SetOrientation +4,
  GetViewMatrix +1). The DWARF-only payment. PedIntelligence.cpp's 7 to 14, put back to 7 by Android's include order.

New files (`2026-11-24-2252-`):

- **platform-header homes (tools):** a typedef and its struct body can have different decl_files. The body goes to
  PC's D3D9 twin of the mbr/ header, which the generic header includes right after the typedef. A decl_file in a .cpp
  sends a type into its .c. rwh's kit, the p2core.h types left (+21, RpClumpClone keeps only +33..+56), the folder
  leads, the rooms after, and aud54's audit.
- **driver header in a core unit (tools):** `_rwDeviceGetHandle` in d3d9device.h, and badevice.c including it, as
  Android's badevice.cpp includes baintogl.h.

New files (`2026-11-24-2256-`):

- **a prototype by its first user (order):** aud53's reasoning for batextur.c. libGTASA defines both statics above
  their user, Android declares every static, and PC shows no place, so it's a plain declaration order.
- **separate objects (tools):** ordz's 65-unit search and its kit, and Route.cpp's CAutoPilot, ColStore.cpp's
  CColTrianglePlane::Set and conversations.cpp's CCurves, which sit where Android's own files would sort.

Extended:

- 11-23-0530 (Android's includes): aud53 found that Android's place isn't the one that works for AudioEngine.cpp's
  AEStreamingChannel.h (2 out of place there, 1 at ordz's), so the "Try" no longer says to use Android's place.
- 11-24-1058 (inlines calling later ones): the census counted SetOrientation as DWARF-backed through GetPosition's
  comment. The DWARF defines it after GetPosition, so its callers didn't wait in the original.
- 11-24-1400 (Android's order in passes): the #3750 count after #4101 and #4106, 281 of 11810 in 93 objects, and
  278 after ordf's #4108, which merged while I worked.
- 11-24-0731 (inline cost): the 1-plus-parameters rule, with a link.
- 11-19-2311 (DWARF-only declarations): #4106 spent two of dod3's to pay a backed definition place.
- 11-24-2113 (decl_file): rwh took the effectPipesD3D9.h lead.
- 11-24-2113 (VC6): `_rwMatrixSetOptimizations` landed in #4105. aud53's check that baresour.h was never in main's
  baclump.c, and a link to the prototype file.
- 11-24-1647 (rooms): the RW rooms after #4105 (d3d9convrt -31..+20, batextur -9..+3, bamatrix -18..+17, baclump
  -9..+14). The game's rooms didn't move with #4101, #4105 or #4106. #4108 then moved carctrl to -16..+27 and
  AEPedSpeech to -8..+32.

`repoint3.py` from cdc0735d7 to aabfbd74d found one cite of ours to move, in 11-22-0402 (skind3d9.c). That file
describes the `sub_7c78a0_inline` helper, which fmc has since removed, so its other cites were stale before these
merges, and I left it alone. From aabfbd74d to 27d2206eb it moved carctrl.cpp cites in 12 places by two lines, all
unique matches.

**Learned:**

- Android's header shows an inline's body but not where it went. libGTASA's specification DIEs do, and the place
  decides which of the original's functions waited.
- A same-bytes move of an inline body can still move other units' emission order both ways: freed callers, and units
  that had leaned on its IL. Check every object with `link7.py --compare`.
- A placement no binary could show is a declaration order, not an invented form.

**Next:** the leads the passes left. QuadBike's PreRender through matrix.h's `Translate(float, float, float)` (about +4
everywhere, in the precompiled header). aud55's comment fix for Placeable.h:94-96, for whoever holds Placeable.h's
#3750 claim. p2core.h's three chase types, which need a backed +33..+56 in baclump.c. The skin2/win and p2/d3d9
folder moves, and the autopilot.cpp, ColTriangle.cpp and curves.cpp splits, which need config changes the maintainer
makes.
