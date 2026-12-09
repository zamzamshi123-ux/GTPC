# VC6's symbol count includes type declarations, so check the DWARF for types our file merged before calling a placement count-blocked

Family: tools

**Symptom:** a RenderWare (VC6) draft matches only with its declarations in a place libGTASA's DWARF contradicts, and at
the DWARF's place it needs a few more symbols ahead of it. Nothing in the file seems to be missing: every global,
static and function the DWARF lists is declared. `_RpClumpClone` (749f70, FAKEMATCH #2663): dpl (#3402) moved the
free lists and their parameters to the top of baclump.c, because beside their setters, where the DWARF declares them
(decl_lines 1662-1694), RpClumpClone needed 3 more declarations ahead of DestroyClumpCamera. Before that, the pad was 5
unused externs (#3236). The two reloads where its atomic loop's exits join follow a symbol-number window
(baclump.c:1322-1330).

**Try:** compare the file's type declarations with the DWARF's type DIEs whose decl_file is the unit, too. The front
end numbers each struct tag and typedef as it does a global, so a type that our file folded into another one is a
symbol short. We had one `rpClumpFrameExt` for both clump extensions. libGTASA's DWARF declares two types,
`RpClumpCameraExt` and `RpClumpLightExt` (baclump.cpp:96-107, ahead of the file's statics). rwt (#3783) declared both
as the DWARF has them, with Android's macros (baclump.c:36-62), and put the free lists back beside their setters
(baclump.c:905-926). RpClumpClone matched with no pad and the tag went. The second struct and its typedef alone were
enough. The DWARF's `const` lightExt/cameraExt locals in the destroy callbacks and the getters (baclump.c:520, 530,
533, 540) changed nothing, and went in as the DWARF's too. 749f70's room by crU's cwprobe went from -4..+32 to
-3..+30. cl 13 counts types the same way (`struct S { int x; };` costs 8 numbers in crB's measurements,
[11-20-0038](2026-11-20-0038-parameter-names-cost-no-symbols-and-what-a-function-bodys-statements-cost.md)), so the
same check applies to a game unit's types before it pays with extra declarations.
