# A row at an indent-plus-four column is a continuation line, which recovers a statement's text

Folded into docs/decompiling.md#the-originals-debug-info on 2026-11-14.

Family: order

**Symptom:** libGTASA's rows for a statement sit at columns that fit no spelling on one line (an operator at 43 and
another at 60 where `length = (...)` puts them elsewhere), and VC6 cancels or reorders arithmetic the original keeps
(`lea eax, [eax + ecx + 1]; sub eax, ecx`).

**Try:** fit the columns as continuation lines indented four more than the statement: a call at statement column + 4
is the right-hand side of the line above (`trisUsed = startTrisUsed + 1 +` / `    TriStripFollow(...)`), and a
bracketed operand at + 4 starts the next line (`length =` / `    (trisUsed - startTrisUsed) -` / `    (buildStrip->stripLen
- (trisUsed - startTrisUsed));`). BuildMeshGenerateExhaustiveTriStrip (75a960) went from 131 to 0 with that score, the
DWARF's startTrisUsed and two store orders; earlier passes had tried twelve spellings of the same arithmetic without the
written-out score.
