# Where r15c puts each construct's row: the column conventions round 4 calibrated

Family: tools

**Symptom:** a libGTASA row's column doesn't sit where you'd expect for the construct you think it belongs to, so the
original's spelling can't be read off it. Is the row at the member or at the pointer, at the `=` or at the value, at
the conversion or at the operator? Reading a convention wrong turns a spelling difference into a phantom one, or the
reverse.

**Try:** use the conventions below, each confirmed by round 4 (2026-11-25) with r15c compiles (fm's `rwdw2/acc.sh`,
colk's colfit) and libGTASA's own rows (`../gtasa-android/tools/lines.py ... --cols`). Lines and columns marked
"libGTASA" are libGTASA's source lines, not ours. Columns are 1-based bytes, and a tab counts as one. The method that
uses them is in
[11-26-0033](2026-11-26-0033-the-originals-text-can-be-rebuilt-from-libgtasas-line-and-column-table-fit-candidates-with-colfit-then-test-the-fitting-text-under-cl-13.md).

| construct | its row's column | shown by | earlier file |
|---|---|---|---|
| a member read, `a[i].m` or `p->m` | the member's name | aud62: skidmarks.cpp 452:23 (libGTASA), `switch(pSkidmark->Type)` | [11-25-1842](2026-11-25-1842-clang-puts-a-member-reads-row-at-the-member-names-column-for-an-array-element-as-for-a-pointer-so-the-operands-length-not-a-bracket-tells-the-spellings-apart.md) |
| an assignment, `=`, `+=`, `-=` | the `=` (the operator) | r4a: r15c `p[0].x = s` gives :9; r4d: roadblocks.cpp 947/948 (libGTASA), the `+=` of `OurMat.tx +=` at 14 (three tabs) | [11-20-1318](2026-11-20-1318-a-parameter-that-shadows-a-member-is-written-this-arrow-member-and-the-equals-column-tells-the-spellings-apart.md) |
| a binary operator | the operator | r4b: carctrl.cpp 3061 (libGTASA) `+` 41, `&` 90, `-` 95, `*` 100 | [11-14-0130](2026-11-14-0130-a-rows-columns-give-an-expressions-shape-check-them-with-r15c-clang.md) |
| `&&`, `\|\|` | its left compare, at the operator's column; the `if` row is at the condition's start | aud62: 501:54; r4d: PlayerPed.cpp 2240:5/42/75 (libGTASA) | [11-14-1155](2026-11-14-1155-a-search-loops-exit-at-its-keywords-column-is-a-test-in-its-condition.md) |
| an implicit int-to-float conversion | the innermost bracket that encloses its whole operand, not the operator | r4b: 3061:15 (libGTASA), the first `(` of `(((... & 7) - 3) * 0.009f` | [11-23-0656](2026-11-23-0656-an-implicit-conversion-sits-where-the-converted-expression-starts-so-conversions-and-widening-loads-are-column-anchors-besides-the-operators.md) |
| a UInt16 member load that integral promotion widens | the start of the operand (the pointer's column), not the member name | r4b: 3061:20 (libGTASA), `pVehicle->RandomSeed` | |
| a macro | the macro name's column for the whole expansion; tokens passed as arguments keep their own columns | r4a: CustomRoadsignMgr.cpp 853:3 (libGTASA); 999:75/82 inside RpGeometryTriangleSetVertexIndices' arguments | [11-23-0230](2026-11-23-0230-a-macros-operations-take-the-macro-names-column-and-an-operator-outside-it-keeps-its-own-so-the-columns-show-the-operand-order.md) |
| a constant leading `&&` operand that folds | no row: the compare carries the condition's start column, as `if (cmp)` alone would | r4c: tiny cases t1A-D; aud67: projectileinfo.cpp 849:11 (libGTASA) | [11-15-1410](2026-11-15-1410-a-loop-branch-on-an-and-column-means-a-folded-second-term.md) |
| a line-0 row | the column is left over from the row before; only the line 0 is evidence | aud67: roadblocks.cpp 0:25 right after 189:25 (libGTASA) | [11-14-0243](2026-11-14-0243-a-line-0-row-on-plain-code-is-two-copies-clang-hoisted-or-merged.md) |
| an inlined call | none: `DW_AT_call_line` only, no call column | colk, aud67 | |
| a case body | two tab levels below its `switch`, the labels one | r4g: ProcessAllSearchLights' switch at column 5, its case bodies at six tabs; AddScriptCheckpoint 870:25 (libGTASA, script9.cpp) | [11-21-0240](2026-11-21-0240-a-uniform-plus-1-before-the-code-in-a-case-body-is-the-originals-deeper-case-indent.md) |
| a line 3 columns right of its depth | tab plus spaces (mixed indentation), not three more characters | r4a: CustomRoadsignMgr.cpp 787, 999-1004, 1018-1019 (libGTASA); r4d: roadblocks.cpp 782/783 +6 | [11-19-2311](2026-11-19-2311-a-column-that-stays-put-whatever-the-blocks-depth-is-the-lines-own-mixed-whitespace.md) |

Four of these are new this round. A promoted load and a conversion each anchor a column at the operand's start,
which is how r4b found the cast in UpdateCarOnRails' wobble lines
([11-25-2234](2026-11-25-2234-a-casts-place-inside-a-sum-pinned-by-libgtasas-columns-can-give-the-late-numbering-a-dead-block-stood-in-for.md)).
A macro's argument tokens keep their own columns, so a one-column statement whose arguments still have columns is a
macro call, not a misread. A folded leading operand and an inlined call leave nothing, so a candidate that adds or
drops one fits the same rows. Fold the case depth and any mixed indentation into the line's start before reading the
rest of its columns. Otherwise every column on the line is off by the same amount, which looks like a longer first
token.
