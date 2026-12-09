# Cite libGTASA's rows by their absolute line, and a DWARF local by the function that holds it

Family: tools

**Symptom:** a cite in a comment, a symptom file or a result file names a libGTASA row or DWARF line that isn't where
the cite says. `tools/lines.py --cols` has nothing at that line, or the DWARF local at that line is in another function
with the same name. Two passes copied such numbers on:

- fin2's result file and PR body gave `CPhysical::ProcessCollision`'s three cast stores as rows 358:47, 363:41 and
  368:44. lines.py has them at Physical.cpp:1495:47, 1500:41 and 1505:44 (aud28, #3888), so 1137 lower, numbered
  from some point of fin2's own. cst's result file gives `CBike::ProcessRiderAnims`' CBmx store as 43:39. That is
  Bike.cpp:5628:39, counted from the function's first row (5585:0), as cst's `kit/spl.py` prints it.
- RealTimeShadow.cpp's two RV notes on `bgColor` (ool, #3846) cited the wrong DWARF line for each overload of
  `CShadowCamera::Update` (aud27, #3872). libGTASA has two `bgColor` locals: DWARF line 259 is in
  `_ZN13CShadowCamera6UpdateEP7RpClumpbP4CPed`, mobile's `Update(RpClump *, bool, CPed *)`, and 356 is in
  `_ZN13CShadowCamera6UpdateEP8RpAtomic`. The notes said 356 for the RpClump one, and called 356 the RpClump overload's in
  the RpAtomic one. aud27 fixed both comments (RealTimeShadow.cpp:186 and :223).

**Try:** cite what `python3 tools/lines.py lib/armeabi-v7a/libGTASA.so <mangled> --cols` prints in ../gtasa-android:
the file, the absolute line and the column. When a tool or another agent's file gives a short number for a big file,
check it against lines.py before copying it. A splice tool's output can be counted from the function's start, and
Android's text has 4-space levels where libGTASA has one tab each, so its columns differ too. For a DWARF local, find the
subprogram that holds it first. In `llvm-dwarfdump` output that is the `DW_TAG_subprogram` it is nested under (its
lexical blocks and inlined calls sit in between). That DIE's `DW_AT_specification` or `DW_AT_abstract_origin` gives the
mangled name, which tells the overloads apart. Do that before
citing the local's `decl_line` for a function whose name is overloaded.

**Our own line numbers go stale between writing and merging (aud31, #3919).** libGTASA's lines never move, but ours
do. doc33 (#3912) cited our lines as they stood on main 633808be6. #3908 and #3910 merged before it and #3913 after
it, and those PRs removed defines and wrote out inlines file by file. aud31 sampled 25 of doc33's cites and found 8 stale
at merge and 1 wrong. One was Stats.cpp 1515, which was 1521 by then. The cvc form at Stats.cpp 1141 had moved to
1147 and changed too. aud30's three Vehicle.cpp/PostEffects.cpp/script11.cpp cites shifted the same way after #3909.
Since then the `#3750` reorder PRs (#3921, #3924) have moved whole functions, so a cite can jump by hundreds of lines.
`CBulletTraces::Render`'s line went from specialfx.cpp:1318 to 1488 between cvc and this note. Before a PR goes up,
merge the latest main and re-grep every line you cite in our tree. A function's name and the libGTASA row are the
parts of a cite that stay true.

**A local of an inlined copy is cited as that copy (aud34, #3959).** An inline that clang expanded into another
function has its locals in that function's `DW_TAG_inlined_subroutine`. That's valid evidence for the abstract local,
but its ranges belong to the host, not to the inline's own out-of-line body. `CQuaternion::Slerp`'s five-argument
form has an out-of-line copy at 450634, where `fAlpha` is D0 over [+0xaa,+0xfa), that is [4506de,45072e). It is also
inlined into the three-argument `Slerp` at 45074c (call line 290), where `fAlpha` is D0 over [+0x104,+0x154), that is
[450850,4508a0). So a cite of [450850,4508a0) names the copy inlined into 45074c, as doc35's Slerp file does
([11-23-1015](2026-11-23-1015-pair-a-local-with-a-differently-named-dwarf-local-by-declaration-line-block-type-and-the-use-rows-columns-and-rename-only-where-one-candidate-is-left.md)).
Give the host function and the address, as for an overload.
