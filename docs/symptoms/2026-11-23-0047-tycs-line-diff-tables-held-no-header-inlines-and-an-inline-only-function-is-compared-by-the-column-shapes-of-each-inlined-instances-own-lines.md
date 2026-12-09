# tyc's line-diff tables held no header inlines, and an inline-only function is compared by the column shapes of each inlined instance's own lines

Family: tools

**Symptom:** a row rule swept "over every function" (the `&&` split, chained stores, declared types, scopes, call
lines) never looks at a header inline. tyc's line-diff tables, which those sweeps have run on, held 9,147 of the 17,105
matched cl 13 functions of src/Game, all `.cpp` bodies: p3d's header compare
([11-20-1050](2026-11-20-1050-header-inlines-compare-through-a-vfs-overlay-of-androids-header-and-a-body-scoped-char-macro-keeps-8-bit-texts-columns.md))
fed the DWARF sweeps of its day, not these tables. Or line-diff stops at `<mangled> isn't in libGTASA.so` for a header
function libGTASA only ever inlined.

**Try:** use cov's kit and tables (#3847, `~/.cache/gtasa-pc/fm/cov/`: `README.txt`, `kit/`, `out/ld-cov.jsonl`).
`kit/csweep.py` writes one record per address. It falls back to rsw6's header mode for every "no definition of X in
<unit>.cpp", for namespace-scope inlines as well as in-class ones, and finds operators the old `operator\s*\(` grep
missed (`operator+=(`). It also applies a rewrite row whose line drifted on the nearest line with its text (44), grafts
our body under Android's head where only the head fails to compile (32), and tries Android's other overloads on
"redefinition of" (15). That took the tables from 9,147 to 10,279 functions, 1,041 of them header inlines with an
out-of-line copy in libGTASA. `kit/classify.py` says why each of the rest has none (`out/cls-summary.txt`): 2,764 have
no source (1,813 `$E` initialisers and atexit thunks, 562 compiler helpers, 389 STL/CRT), 1,961 are inline-only, 966
have no Android text, 509 are class-template members (line-diff's name parse stops at `<`), and 502 don't compile in
Android's file (PC-only members and types, DirectX, PC parameters).

An inline-only function (abstract DIE, no out-of-line copy) has no rows of its own, only its inlined instances'.
`kit/inl.py` compares those: for each `DW_TAG_inlined_subroutine` of its abstract DIE it takes the rows in the header's
own lines, leaving out nested inlines, whose rows belong to them. An instance has no prologue, epilogue or return rows
and its depth is unknown, so it tests column shapes: a libGTASA line fits when its columns are a subset of the side's
columns plus one constant for that line. Over 1,961 functions: 141 fit, 356 both differ, 5 ours differs, 5 ours is
better, 1,112 have only one-column lines (nothing to test), 199 no instances, 145 errors. `kit/ipan.py` gives the
abstract DIEs' variable trees to tyc's `tchk.py` and rsw7's `scope.py`: 73 locals paired, and the two `TYPEDEF`
mismatches landed as `int i` in CAcquaintance::Initialise/From (PedType.h, same bytes). hin (#3855) ran parameter
names and flat counters over the same set
([11-20-0038](2026-11-20-0038-parameter-names-cost-no-symbols-and-what-a-function-bodys-statements-cost.md),
[11-20-2154](2026-11-20-2154-a-for-init-counter-gets-its-own-block-even-when-the-loop-is-the-whole-body-and-the-dwarf-dump-finds-the-loops-line-diff-cant-map.md)).
A row rule run over the 1,132 newly covered functions found little: no chain line, three `&&` candidates (all mobile
rewrites or layout), and IsUserModel/IsUserType's block (2DEffect.h), whose `i` and `b` share one lexical block, a lead.
