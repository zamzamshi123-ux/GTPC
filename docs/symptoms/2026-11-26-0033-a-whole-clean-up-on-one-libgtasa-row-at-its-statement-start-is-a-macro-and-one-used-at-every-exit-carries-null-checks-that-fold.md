# A whole clean-up on one libGTASA row at its statement start is a macro, and one used at every exit carries NULL checks that fold

Family: calls

**Symptom:** a function's failure exits each write out a clean-up (a loop that destroys materials, then
RpGeometryDestroy, then RpAtomicDestroy), and its per-vertex copies and scales are written member by member. It
matches only with a pad that has no meaning, such as `CCustomRoadsignMgr::CreateRoadsignAtomicA` (6feda0, FAKEMATCH
#2671) and its 39 incremented floats, which stood in for a pool of C2 temporaries.

**Try:** look for statements whose code libGTASA puts on a single row. A separate call always gets its own row in
r15c: Android's written-out clean-up compiles to three rows (its 392:17, 393:17 and 395:9). But libGTASA has each
failure exit's whole clean-up on one row at the statement's start: 775:4, 804:3, 1032:3 (the material loop and
RpGeometryDestroy, +0x37c to +0x3aa) and 1038:3 (the loop, RpGeometryDestroy and RpAtomicDestroy), all libGTASA's
CustomRoadsignMgr.cpp. So each exit is one macro. The exits have different live pointers, so to be one macro at all
five it needs NULL checks on pGeometry and pAtomic, which fold away where the pointer is still NULL. That in turn needs
the pointers NULL-initialised, and the DWARF can't object: r15c gives identical location lists with or without the
initialisers. The copies (853-856) and scales (859-862) are one row at column 3 per vertex. An assignment's row is at
its `=`, so a written-out copy would have a row per member, and these are macros too
([11-26-0033 conventions](2026-11-26-0033-where-r15c-puts-each-constructs-row-the-column-conventions-round-4-calibrated.md)).

r4a (#4159) landed `DESTROY_ROADSIGN_PARTS()`, `COPY_VERTEX` and `SCALE_VERTEX` (main's CustomRoadsignMgr.cpp:123-154,
names invented and marked, `#undef`'d after the function), and the pad went. On r15c, the macro text compiles to
libGTASA's exact 1060 bytes, with rows 775, 804, 853-862, 1032 and 1038 matching and the same location lists, scopes
and inlined calls. aud68 re-ran it with colfit: 109 rows, as libGTASA has (Android's text has 137), with every macro
site `both`. Android's written-out text is also `same instructions` on r15c, so r15c's bytes don't pick the text.
Only the rows do.

On the cl 13 side, the macro's shape is what moves the temporaries. A `do { } while (0)` wrapper adds C2 IL, and that
moved roadsign's late temporaries by a pool. Brackets round a multiply's member reads, `((a)->x) * ((s)->x)`, add
early temporaries, while a bracket round the whole product, `(a * s)`, changes the code (the copy no longer folds into
the scale). With the wrapper and the bracketed reads, 6feda0 matches (late temporaries tv1094 to tv1158). r15c sees
neither the wrapper nor the brackets: aud68's control with a plain `{ }` block and unbracketed reads scores the same
rows and instructions. aud68 judged both readable. The wrapper is the SDK's own idiom (rwplcore.h:1126 and 1130:
`MACRO_START` is `do`, `MACRO_STOP` is `while(0)`, round every multi-statement macro such as RwV3dAddMacro, which this
function calls). The member brackets are RwV3dAddMacro's style without its outer bracket, and `((a)->x) * ((b)->x)`
is RwV3dDotProductMacro's text verbatim (rwplcore.h:4718), so aud68 found the count honest too
([11-26-0320 brackets](2026-11-26-0320-a-bracket-is-honest-as-one-pair-or-as-the-sdks-own-macro-text-and-a-pad-only-when-nested-or-counted-whatever-the-bytes-need.md)).
They fall under the 2026-11-20 class UB (a bracket the columns can't see), and the landed comment is that plain note.

Earlier one-column findings were about single expressions
([11-14-0248](2026-11-14-0248-a-macros-expansion-has-one-column-a-written-out-sum-has-one-per-operator.md),
[11-19-2311](2026-11-19-2311-a-pointer-member-call-at-the-statements-column-is-a-macro-at-the-methods-column-a-plain-call.md)).
This one covers a multi-statement body, calls included. A call inside a macro takes the macro's column, as every
token of the expansion does, so a row that holds several calls at the statement's first column is a macro call.
