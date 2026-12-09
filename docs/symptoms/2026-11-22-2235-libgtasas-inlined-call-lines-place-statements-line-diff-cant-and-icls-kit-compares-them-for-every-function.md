# libGTASA's inlined-call lines place statements line-diff can't, and icl's kit compares them for every function

Family: tools

**Symptom:** line-diff leaves a statement unplaced, or maps it to the wrong line, and libGTASA's rows say nothing
there. This is usually a declaration with an initialiser, or a statement whose code is all an inline getter's
(`GetHeadPtr()`, `GetSize()`, `DotProduct(...)`). line-diff pairs main-file rows, and a statement whose code all comes
from an inlined callee has none: its rows carry the header's file and line.

**Try:** compare the `DW_TAG_inlined_subroutine` records instead. Each one keeps `DW_AT_call_line`, the line of the
call in the caller's file. There's no `DW_AT_call_column` (clang 5): nol5's dump of libGTASA has 82,661 inlined
records, all with a call line and none with a call column, and our r15c objects have none either. So compare the
lines, which is as close as the records get
([11-19-2311](2026-11-19-2311-a-pointer-member-call-at-the-statements-column-is-a-macro-at-the-methods-column-a-plain-call.md)
uses the same fact). icl (#3839) built the comparison for every mapped function, in `~/.cache/gtasa-pc/fm/icl/kit/`
(run it unsandboxed):

- `dwtree.py DUMP|OBJ OUT.json` lists, for each concrete subprogram, the inlined records (call file and line, callee,
  inline depth, block depth) and its own locals (name, decl_line, block depth, whether it has a location). Names are
  resolved through abstract_origin and specification. `out/lib-tree.json` is libGTASA's: 19,511 subprograms and
  82,661 records.
- `sweep.py` (through `run.sh`) runs rsw6's and tyc's line-diff sweep, and keeps the dwtree record of our final r15c
  object next to both sides' rows and line-diff's map. It wrote `out/sw-ae.jsonl` and `out/sw-fw.jsonl`, 9,147
  functions.
- `compare.py LIBTREE OUT SWEEP...` pairs our depth-0 records with libGTASA's callee by callee, in line order. It maps
  our line through line-diff's chain and gives each pair a kind:
  - `ok`;
  - `decl`: a call on a local's decl_line on one side only, so `T x = f();` against `T x; x = f();`;
  - `anchor`: the original's call line is one that line-diff pairs with another of ours;
  - `order`: two callees cross;
  - `sameline`: one line against several;
  - `rowsplit`: ours has rows mapped elsewhere and the original's line has none;
  - `miss`/`extra`: a callee on one side only, which is inl's ground;
  - `offset`: neither side has rows and the line is off the interpolation, which is weak.
- `report.py CMP OUT.tsv` writes one line per mismatch (kind, address, file, function, callee, our line, the
  original's line, a note), flagging tagged, count-fragile and Camera functions. `merges.py` lists plain `x = ...;`
  merge candidates, and `show.py ADDR` prints our text with its rows, inlines, locals and map beside libGTASA's lines.

The full output is in `out/cmp-all.jsonl` (5,548 functions with inlined records, 39,101 pairs) and `out/rep-all.tsv`
(12,580 mismatches in 2,448 functions). By kind: 7,389 offset, 1,517 miss, 703 order (75 functions), 690 rowsplit,
220 anchor (106 functions), 162 decl split (78), 120 decl merge (72). The `decl` merges are what landed: icl moved 24
declarations onto their initialisers' lines, all the same bytes
([11-20-0710](2026-11-20-0710-an-inlined-calls-call-line-places-an-assignment-and-locals-on-one-declaration-line-are-one-declaration.md)).
It also landed one split, `CWorld::FindObjectsIntersectingAngledCollisionBox` (568ff0, World.cpp:2534-2540): four
locals on one declaration line, assigned on the next four lines.

Most of the other kinds are leads. The `anchor` hits in carai's GetCarToGoToCoors* functions put SetStatus on the
GetStatus test's line: one-line ifs, which icl2 (#3852) landed there and at 20 more sites
([11-23-0047](2026-11-23-0047-an-inlined-call-whose-call-line-is-its-ifs-row-line-was-a-one-line-if.md)). The `order` hits are mostly a for-step written as the body's last statement
([11-20-0711](2026-11-20-0711-a-for-whose-counter-step-is-a-statement-at-the-bodys-end-in-libgtasa-was-a-while-and-cl-takes-it.md)),
as in CheckCameraCollisionPeds/Buildings/Vehicles/Objects. The `decl split` and `rowsplit` hits are mostly wrapped
initialisers and conditions, which are layout. icl's PR body lists the loop-form leads, `T p = GetHeadPtr();` on the
declaration line where ours has `for (p = ...;`; icl2 landed eight of them with the same bytes
([11-23-0047](2026-11-23-0047-cl-13-gives-the-same-bytes-for-a-for-or-a-while-loop-head-and-for-swapped-independent-inline-setters-but-not-two-stores-to-one-object-or-swapped-and-operands.md)).
`dwcmp --inlined` doesn't print the inlined records that match, so compare a splice's call lines with icl2's `icmp.py`
(`~/.cache/gtasa-pc/fm/icl2/kit/`), which runs dwtree on the spliced object. Weigh a record our text lacks against PC's bytes before treating it
as a dropped statement
([11-22-1124](2026-11-22-1124-a-libgtasa-inlined-call-our-text-lacks-can-be-a-statement-mobile-added-so-check-pcs-bytes-before-calling-it-a-payment.md)).

**A `decl` mismatch is a false positive when both sides wrap the declaration (tgrA, 2026-11-23).** compare.py's
`decl` kind for "declared in ours, initialised later in the original" also fires when both sides wrap a declaration
(`const float x =`, with the call on the next line), so that the call is at the declaration's line + 1 on each side.
Nothing differs there. tgrA found it in `CPedGeometryAnalyser::ComputeRouteRoundEntityBoundingBox` (5f3dd0), whose
`fRadiusBlockage1` and `fRadiusBlockage2` are wrapped on both sides (PedGeometryAnalyser.cpp:1207-1210). Before reading
a `decl` hit as an initialiser that came later, check whether our own call is on the declaration's next line too.

**The `miss` and `extra` kinds (wro, #3931).** A `miss` or `extra` is a helper call against a written-out body only where
our text and Android's differ at the mapped line. wro's filter left 458 of about 2,000 records to read by hand, and
icl's scripts default to `.wt/icl`, so pass `WT=<your worktree>`
([11-23-1237](2026-11-23-1237-an-icl-miss-or-extra-record-is-a-helper-call-against-a-written-out-body-only-where-the-two-texts-differ-at-the-mapped-line-and-cl-13-gave-both-the-same-bytes-at-eleven-sites.md)).
