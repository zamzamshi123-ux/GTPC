# 2026-11-21: symptoms from the audit, lever-set, data and single-return passes (doc13)

**Done:** went through the rules written down since doc12 (#3659): aud11 #3655, lev2 #3656, wcf's fix of #3645 (open),
cnr #3660, datF #3661 and aud12 #3664. crN (#3663) wrote its own file,
[an lea's base/index swap in a loop is a loop temporary's rank window](../symptoms/2026-11-21-0315-an-leas-base-and-index-swapped-in-a-loop-is-a-strength-reduced-temporarys-rank-window-work-it-out-before-trying-forms.md),
which explains CastShadowEntityXY's nearest lever-set miss, so it's cited there, not repeated.

New files:

- floats: [a degree constant one ulp apart in PC and libGTASA was an expression](../symptoms/2026-11-21-0355-a-degree-constant-one-ulp-apart-in-pc-and-libgtasa-was-an-expression-cl-folds-in-double-and-clang-per-float-op.md) (wcf),
  [compare a row's first operator column with a never-bracketed sister row](../symptoms/2026-11-21-0406-to-tell-whether-a-bracket-was-there-compare-the-rows-first-operator-column-with-a-never-bracketed-sister-row.md) (aud12);
- data: [a file static's DWARF declaration line gives the definition order where Android's text disagrees](../symptoms/2026-11-21-0358-a-file-statics-dwarf-declaration-line-gives-the-definition-order-where-androids-text-disagrees-and-a-class-statics-definition-has-none.md) (aud11, aud12),
  [a C global without a value is a common in cl 13](../symptoms/2026-11-21-0359-a-c-global-without-a-value-is-a-common-in-cl-13-so-one-inside-a-files-bss-needs-an-initialiser-and-so-does-everything-after-it.md) (datF),
  [an SDK static whose reader comes out with other registers is a global](../symptoms/2026-11-21-0400-an-sdk-static-the-games-copy-reads-with-other-registers-is-a-global-there.md) (datF),
  [no definition puts a zero global after the header constants under /Yu](../symptoms/2026-11-21-0401-under-the-precompiled-header-no-definition-puts-a-zero-global-after-the-dynamically-initialised-header-constants.md) (datF),
  [libGTASA's DWARF keeps typedef names](../symptoms/2026-11-21-0401-libgtasas-dwarf-keeps-typedef-names-so-a-plain-int-there-backs-int-over-int32.md) (aud11);
- classes: [DW_AT_accessibility gives an undefined declaration's access section](../symptoms/2026-11-21-0401-dw-at-accessibility-gives-the-access-section-of-a-declaration-nothing-defines.md) (aud11);
- calls: [one unit has one inline body](../symptoms/2026-11-21-0406-one-unit-has-one-inline-body-so-a-header-form-that-fits-one-call-site-and-not-another-is-a-lever.md) (aud12, against lev2's CosTabel piece);
- tools: [a static member made const changes every reader's alias row](../symptoms/2026-11-21-0401-a-static-member-made-const-changes-every-readers-alias-row-from-2ea-to-2eb.md) (aud11),
  [splice before reading a one-column offset as a macro](../symptoms/2026-11-21-0403-splice-a-written-out-form-before-reading-a-one-column-offset-as-a-macro-as-a-bracket-or-alignment-spaces-shift-the-columns.md) (cnr).

Extended rather than duplicated:
- 11-21-0118: file constants as `static TweakFloat` before their readers still come out as the file's own `.rdata`,
  so the `extern` device isn't needed (wcf; Stats.cpp's four blocks are a lead).
- 11-20-1028: cnr landed the single returns as class U notes, with GetDoorStatus's same-value default and
  CTaskComplexSequence::CreateNextSubTask's NULL arms.
- 11-20-1528: a DWARF block local backs the `else` (CanCopJoinPursuit, cnr).
- 11-21-0242: lev2's -1/+1 pair in CGarage::Update (equal net count isn't enough) and ParseToken's one carrying local.
- 11-21-0117: an untagged omission can stop being needed too (World's DWARF `Diff`, cnr).

**Learned:** three of the rules are about what one piece of evidence can and can't say: a site that matches with
either body chooses nothing, a class static's definition has no line to order it, and a hand count of columns misses
brackets and alignment that a splice reproduces. In each the fix was to look for the evidence that does decide (every
inline site, the file-scope globals' lines, a compiled splice) before landing or tagging.

**Next:** Stats.cpp's TweakFloat blocks as statics before their readers (needs `try-func.py --all`, 55a780);
TaskGoTo.cpp's `g_PedIkDiffDot`/`g_VehicleAtRestSqr` order (DWARF 63 < 65, unmeasured); Stats'
GetFatAndMuscleModifier single return with U arms once #3645 lands.
