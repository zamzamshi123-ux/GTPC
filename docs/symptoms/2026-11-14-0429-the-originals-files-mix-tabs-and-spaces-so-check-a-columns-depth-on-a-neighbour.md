# The original's files mix tabs and spaces, so check a column's depth against a neighbouring line

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: tools

**Symptom:** a statement's column in the original's line table (`lines.py --cols` in ../gtasa-android) is read as its
nesting depth, one column per tab, to say whether Android's text has dropped an `if` or a block round it.

**Try:** read the depth only after checking how the lines next to it are indented, as one function can mix both.
`CSkidmarks::Render`'s RwRenderStateSet calls (skidmarks.cpp:290, 291, 293 and 294) have their rows at column 5, while
the statements between them (292, 297) and the `for` over the marks (442:2) are at column 2, one tab; read as tabs, the
calls would be four levels deep in a run of top-level statements, so they're most likely indented with four spaces. Compare a line whose shape is fixed, such as a declaration's `=` against
its type's length (`\tCustomEnvMapPipeMaterialData *pData = *ppData;` puts `*ppData` at 40 with one tab and at 43 with
four spaces), before trusting a column that implies extra nesting.
