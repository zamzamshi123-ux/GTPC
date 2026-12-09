# 2026-11-26: doc55, round 4: the original's text from libGTASA's columns, eight issues closed, one reopened

**Done (this pass).** Round 4's method and findings as symptom files, and the round's record below. Eight new files
and updates to four:

- **The method** ([11-26-0033 method](../symptoms/2026-11-26-0033-the-originals-text-can-be-rebuilt-from-libgtasas-line-and-column-table-fit-candidates-with-colfit-then-test-the-fitting-text-under-cl-13.md)):
  rebuild the original's spelling from libGTASA's line and column table, then compile it with cl 13. It covers colk's
  colfit (usage, validation, how to rebuild it from acc.sh and lines.py, and the fact that it lives in the
  coordinator's cache, `~/.cache/gtasa-pc/fm/colk/`, not in the repo), retabbing Android's text first, and what the
  columns can't show: bracket counts, line-0 columns, inlined calls' columns, folded operands.
- **The conventions** ([11-26-0033 conventions](../symptoms/2026-11-26-0033-where-r15c-puts-each-constructs-row-the-column-conventions-round-4-calibrated.md)):
  one table of where r15c puts each construct's row, with the round's evidence and the earlier file for each.
- **One finding per fix:** the flag set in both arms behind GenerateRoadBlocks' folded test, read from libGTASA's
  line-0 stores (r4c, aud67,
  [flag](../symptoms/2026-11-26-0033-a-folded-flag-test-can-be-the-originals-test-of-a-flag-it-sets-in-both-arms-and-libgtasas-line-0-stores-show-it.md));
  bracket positions but never counts (r4f, aud65,
  [counts](../symptoms/2026-11-26-0033-libgtasas-columns-pin-a-brackets-position-never-a-count-so-fit-a-one-pair-whitespace-padded-form-before-calling-a-count-backed.md));
  macros revealed by single rows (r4a, aud68,
  [macros](../symptoms/2026-11-26-0033-a-whole-clean-up-on-one-libgtasa-row-at-its-statement-start-is-a-macro-and-one-used-at-every-exit-carries-null-checks-that-fold.md));
  CStreaming's txd pair at a DWARF gap, with aud66's copy order
  ([gap](../symptoms/2026-11-26-0033-a-run-of-declaration-less-lines-in-a-classs-dwarf-in-its-groups-order-is-where-mobile-dropped-members-and-pcs-copy-order-confirms-it.md));
  #4010's text being Android's
  ([rdata](../symptoms/2026-11-26-0033-a-column-fit-can-prove-androids-text-is-the-originals-so-an-rdata-order-that-needs-another-read-is-the-precompiled-headers-not-the-sources.md));
  aud64's exhaustive check of #4155's cast
  ([cast](../symptoms/2026-11-26-0033-check-a-cast-moved-to-fit-libgtasas-columns-by-running-every-operand-value-through-both-forms.md));
  r4e's first-pair grouping, which replaced two volatile tags with plain brackets
  ([grouping](../symptoms/2026-11-26-0033-vc6-grouping-a-sums-first-two-terms-in-the-statement-that-makes-an-address-temporary-renumbers-it-so-a-plain-bracket-can-replace-a-volatile-rank-read.md)).
  r4d's two findings were already in the folder (11-25-2255, 11-25-2256).
- **Updated:** 11-25-2232 (CameraSync's brackets) has aud65's correction, since its counts aren't column-backed.
  11-25-2234 (#4155's cast) replaces its "y lines' `&`" sentence with aud64's reading: it is the same two-column shift
  as the x lines. 11-25-1407 (only volatile gives a rank) notes r4e's plain bracket. 11-23-0709 (copies in declaration
  order) adds aud66's use of it as evidence of class membership.

**Round 4's record.** Round 4 (2026-11-25 evening) reconstructed the original's text for each tagged site from
libGTASA's rows and columns, then tested it under cl 13. The original's own text gives the original's bytes by
definition, so a tag that round 3 "proved blocked" for the forms it tried could still have a readable form: the
original's. The repository's open issues went from 41 to 32, and the FAKEMATCH and cleanup issues among them from 34
to 26 (checked with gh at 00:47Z).

| PR | agent | issue | result |
|---|---|---|---|
| #4155 | r4b | #2730 closed | UpdateCarOnRails' cast is on the index, not the sum (`+` 49 columns before `&`); the 27-line dead block goes |
| #4156 | r4f | #2291 closed, then reopened | CameraSync's builders use the SDK's macros and `-RwV3dDotProduct`; the nested bracket counts were VC6's (aud65) |
| #4157 | r4g | #3258 closed; #4010 stays | the txd pair are CStreaming members at libGTASA's DWARF gap; #4010's text is Android's, and the PCH differs |
| #4158 | r4c | #3175 closed; #2303 reshaped | the flag set in both arms (libGTASA's line-0 stores); #2303's operands fit the rows, but what they were is unknown |
| #4159 | r4a | #2671 closed | three macros shown by single rows; the 39-float pad goes |
| #4160 | r4d | #2356, #2751 closed | `&&` operand lengths name requiredMotionGroup; `OurMat.tx +=` members (14 columns before GetTranslate's) |
| #4161 | aud65 | #2291 reopened | columns pin bracket positions, not counts; tag back on the counts, comments only |
| #4162 | r4e | #2715, #2762 closed; #2799 down to 8 | VC6 first-pair grouping in the statement that makes the temporary; no libGTASA D3D9 rows, so the evidence is VC6's |

Audits without a PR: aud64 (#4155 sound, with an exhaustive value check), aud66 (#4157 sound, the copy order adds
membership evidence), aud67 (#4158 sound; #2820's `true &&` is still class L steering), aud68 (#4159 stands; the
`do { } while (0)` and member brackets are readable, class UB). Unchanged, with new evidence posted on each issue:
#2881, #2970, #2721 (r4b); #2864, #3039, #2167, #2462, #2726, #2892 (r4f, no shared SDK counterpart in libGTASA);
#2101, #2104, #2735 (r4a); #2672, #2686 (r4d; #2781 is PC-only); #2820, #2739, #2740, #2748 (r4c); #2668, #3024 (r4e).

**Learned.** Columns give characters, so they back a spelling, an operand's length, a member against a local, a macro
or a statement order, and never a bracket count. Fit a one-pair, whitespace-padded form before calling a count backed.
Only the line 0 of a line-0 row counts, never its column. r15c's bytes don't tell texts apart (Android's text is
`same instructions` on most functions), so only the rows do. Retab before scoring, and put case bodies two levels below
their switch.

**Decided.** The method file says what colfit can't see, so the next round tries a one-pair form and reads line-0 rows
by their line alone before landing anything as column-backed. colfit stays in the cache. tools/ is outside this
campaign's remit, so whether it belongs in the repo is the maintainer's call.

**Next.** Run r4c's `l0.py` over the remaining class-T/V tags' functions. Apply the #2730 lesson (fit the
wrong-order expression's own columns) to #2721 via ProcessSphereTriangle's columns. Run r4e's targeted search on the
statements that make #2799's three remaining temporaries. #4010 waits on #3750's per-unit precompiled-header question.
