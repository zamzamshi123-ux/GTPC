# libGTASA's columns can't tell a bracket from a space: under VC6 try both

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-15.

Family: floats

**Symptom:** a RenderWare function matches only with brackets found by search (MatrixMultiply 7f12f0, #2275) or with more
brackets than libGTASA's rows seem to show (VectorMultPoints 7ed670, #2325), and the obvious reading of the rows is
tens of bytes off.

**Try:** read every row of the function as text, then try each character the columns leave free as a space or as a
bracket (one VC6 float node each; integer brackets cost nothing). MatrixMultiply's rows give all twelve elements the
same text over three lines (four for pos): `= ( (a * b) +` / `(c * d) +` / `(e * f) );`, pos as a fourth term last, with
one character between `= ` and the first product's bracket: `(((` is 88 bytes off, RW's own `( (` spacing (as in
rwplcore.h's macros) matches. VectorMultPoints' pos sums need two brackets more than `((image) + (pos))`, and the only
places the rows leave for them are the spaces after the `=` and after the `+`: `=(((image) +((pos))))` matches with no
hunk in `tools/line-diff.py`, where the searched `((((image) + (pos))))` moved the `+` two columns.
