# libGTASA's columns pin a bracket's position, never a count, so fit a one-pair whitespace-padded form before calling a count backed

Family: tools

**Symptom:** libGTASA's rows put an expression's operators and operands at columns that leave several characters
free before an operand, and a nested bracket form fills them exactly, for example `0.5f + ((((scale *
(camera->viewOffset.y)))))` for CameraBuildPerspViewMatrix's `+` at 432:33, `*` at 432:45 and `y` at 432:67 (libGTASA's
bacamera.cpp). That form is what VC6 needs, so it reads as the original's text. r4f landed both view matrix builders
that way in #4156 (main's bacamera.c:228) and closed #2291, as
[11-25-2232](2026-11-25-2232-a-vc6-scheduler-count-in-rw-code-can-come-from-the-brackets-libgtasas-columns-place-with-the-sdks-own-macros.md)
records.

**Try:** before calling a bracket count column-backed, put a one-pair form padded with spaces through colfit (fm's
`colk/colfit.py`, [11-26-0033 method](2026-11-26-0033-the-originals-text-can-be-rebuilt-from-libgtasas-line-and-column-table-fit-candidates-with-colfit-then-test-the-fitting-text-under-cl-13.md)).
The columns show where characters sit, not which characters they are. aud65 (#4161) spliced both builders into
Android's RWMBR bacamera.cpp in libGTASA's line layout (`colfit.py CameraSync FILE --whole --inl`, the inlined
callee's rows compared). The perspective builder's 33 rows came out identical, with the same instructions, for all of
these:

- the landed `0.5f + ((((scale * (camera->viewOffset.y)))))`, with the pos lines `0.5f - ((` and
  `(scale + (RwV3dDotProduct(...)))))`;
- `0.5f + (((scale) * (camera->viewOffset.y)))`;
- `0.5f + ( (scale) * (camera->viewOffset.y))`, one pair round the product in the SDK header's own `( (s))` spacing,
  with one-pair pos sums;
- `0.5f + (   scale * (camera->viewOffset.y))`.

The parallel builder's 31 rows were identical for the landed `(((scale * (camera->viewOffset.y))))` and for
`(  scale * (camera->viewOffset.y))`. The pos sums sit on continuation lines, and the rows don't show a continuation
line's indent, so their counts aren't constrained at all. What the columns do back is the characters: four before
`scale` at 432 (libGTASA's), three at 672.

Under VC6 (whole-file try-func on bacamera.c), the column-fitting one-pair forms are 37 bytes off in CameraSync (from
+120) and 23 in CameraBuildParallelViewMatrix (from +10c), the plain SDK-macro numbers. In r4f's grid of 24
column-consistent forms, only one matches, and moving one pair between lines costs 4 bytes. Each nested pair round
float arithmetic is a VC6 scheduler paren node, so the total and where they sit are the scheduler's payment, the one
the old local macro copies made, moved into the statements. aud65 reopened #2291, narrowed to the counts, and
aud65's #4161 put a `FAKEMATCH (#2291)` paragraph back on them (main's bacamera.c:201 and 337), comments only, same
bytes. The SDK's RwV3dScale/RwV3dIncrementScaled (one row at column 5 per call) and `pos.z =
-RwV3dDotProduct(&cameraLTM->pos, &cameraLTM->at)` (447:9 and 447:10, libGTASA's) stay, because those are backed.

This is the RW case of
[11-15-1338](2026-11-15-1338-libgtasas-columns-cant-tell-a-bracket-from-a-space-so-check-both-under-vc6.md): a
column a space would fill equally well never backs a bracket. A bracket that moves a column is still evidence
([11-23-0659](2026-11-23-0659-a-bracket-libgtasas-columns-can-see-is-evidence-not-class-ub-cl-13-ignored-it-at-twelve-sites-and-every-placement-must-be-tried.md)),
but only for its position, and only once the one-pair form has been tried.

The whole bracket standard (positions from the columns, counts from the SDK's own macro text, and nesting or a padding
count as what makes a pad, not being needed for the bytes) is in
[11-26-0320 brackets](2026-11-26-0320-a-bracket-is-honest-as-one-pair-or-as-the-sdks-own-macro-text-and-a-pad-only-when-nested-or-counted-whatever-the-bytes-need.md).
