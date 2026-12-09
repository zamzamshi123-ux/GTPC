# 2026-11-21: symptoms from the audit, leads, RW-tag and data passes (doc11)

**Done:** went through the rules written down since doc10 (#3632): aud10 #3634, lds5 #3637, rwx #3639, datA #3640 and
datB #3642 (with its Stats.cpp fix). crK (#3638) and crL (#3641) wrote their own files, and datB's journal entry in
#3642 has its sections' details, so those are cited, not repeated.

New files:

- loops: [a loop decrement on line 0 is two decrements merged](../symptoms/2026-11-21-0112-a-loop-decrement-on-line-0-is-two-source-decrements-merged-an-init-of-n-minus-1-and-the-step.md) (aud10),
  [a test row ahead of the body with an unconditional first pass is a `while` after a rowless reset](../symptoms/2026-11-21-0116-a-loop-test-row-ahead-of-the-body-rows-with-an-unconditional-first-pass-is-a-while-after-a-rowless-constant-reset-not-a-do-while.md) (lds5, not landed);
- locals: [a declaration line right before the header's row leaves no line for an init](../symptoms/2026-11-21-0115-a-declaration-line-directly-followed-by-the-loop-headers-row-leaves-no-line-for-a-separate-init.md) (aud10, lds5),
  [a load from an unset slot means PC has no initialiser](../symptoms/2026-11-21-0116-a-load-from-a-locals-slot-on-the-path-that-skips-every-assignment-means-pcs-declaration-has-no-initialiser.md) (lds5),
  [a call's column tells `if (p->F())` from `bool b = p->F();`](../symptoms/2026-11-21-0117-a-member-calls-column-tells-if-p-f-from-bool-b-equals-p-f-which-puts-it-14-columns-later.md) (lds5);
- calls: [a missing inlined `CVector` constructor record doesn't rule out the constructor](../symptoms/2026-11-21-0112-a-missing-inlined-cvector-constructor-record-doesnt-rule-out-the-constructor-the-columns-do.md) (aud10);
- flow: [VC6's `x ? x : 1` is `if (!x) x = 1;`](../symptoms/2026-11-21-0117-vc6-compiles-x-q-x-colon-1-and-x-eq-0-q-1-colon-x-as-the-plain-if-not-x-x-equals-1.md) (rwx);
- floats: [VC6 keeps a bracketed negation sign-first](../symptoms/2026-11-21-0117-vc6-keeps-a-bracketed-negation-sign-first-without-the-brackets-it-negates-the-product-or-folds-the-sign-and-a-split-is-forwarded-back.md) (rwx);
- data: [a file's own `.rdata` constants in definition order](../symptoms/2026-11-21-0118-cl-writes-a-files-own-rdata-constants-in-definition-order-so-define-them-as-one-block-in-the-originals-order.md) (datA),
  [a zeros-only same-file constructor folds into the zero-initialised statics](../symptoms/2026-11-21-0120-an-object-whose-same-file-constructor-only-stores-zeros-lands-with-the-zero-initialised-statics-and-has-no-crt-xcu-entry.md) (dat10, datB);
- tools: [remove a tag's lever on today's main before looking for a stand-in](../symptoms/2026-11-21-0117-a-tags-lever-can-stop-being-needed-after-unrelated-changes-so-remove-it-on-todays-main-before-looking-for-a-stand-in.md) (rwx),
  [data-map's `count` can be an array element](../symptoms/2026-11-21-0120-data-maps-count-status-can-be-wrong-an-unnamed-label-is-often-an-array-or-struct-element-read-at-a-fixed-address.md) (datB),
  [running the data tools and probing windows without count-windows](../symptoms/2026-11-21-0120-run-tool-wont-run-the-data-tools-so-run-them-read-only-with-devenv-env-and-probe-count-windows-with-try-func-and-fi-pads.md) (datA, datB),
  [two data PRs that each fit can overflow a window together](../symptoms/2026-11-21-0120-two-data-placements-that-each-fit-a-count-window-can-overflow-it-together-so-measure-them-combined.md) (datB's fix).

Extended rather than duplicated: 11-20-1524 (InitGearRatios' `=0` from the first instruction, aud10), 11-20-2154 (a
`for`-header counter keeps its block when the loop folds to a memset, aud10) and 11-20-1531 (EventGroup::Flush's
final branch on the first line of a two-line `&&`, lds5).

Corrected: two of doc10's own files were wrong, and each now has a `Superseded by` line, which keeps foldsymptoms.py
from folding it. 11-20-2200 said cl chose `while (--i >= 0)` between two row-fitting forms in RsSetModelTexturePath;
aud10 found libGTASA's decrement on line 0, which neither form gives. 11-20-2158 said no inlined `CVector` constructor
record means member stores; aud10 found r15c leaves no record for Android's constructor text either, and the columns
are what back the member form.

**Learned:** the audit corrected the docs as much as the code. Both doc10 errors came from a splice that compared one
kind of evidence (bytes and rows, or the inlined list) while the deciding one (the decrement's row, the columns) was
left unchecked. A file that reads a rule off one kind of evidence should say which kinds it compared.

**Next:** lds5's ReadConfigData reset and its unshown line wait for a ruling; RemoveAllRandomPeds' missing blank line
(944/945) and AddRelationship's `=+16 =+0` list are still open in aud10's notes.
