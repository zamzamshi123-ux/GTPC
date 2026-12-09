# 2026-11-21: symptoms from the qualifier, header, payment, audit, data and re-sweep passes (doc15)

**Done:** went through the rules found since doc14 (#3677): qul #3674, hty (no PR), pay8 #3676, aud14 #3678, datG
#3679 and rsw3 #3680. crQ (#3681, open) wrote its own three files on VC6's paren nodes, volatile reads and the skin
SDK objects (`2026-11-21-0652-*`), so they aren't repeated here.

New files:

- locals: [`const` on a local or by-value parameter is byte-neutral, and not in the decorated name](../symptoms/2026-11-21-0714-const-on-a-local-or-a-by-value-parameter-is-byte-neutral-under-cl-13-and-doesnt-change-the-decorated-name.md) (qul);
- flow: [one shared call for several case labels doesn't back writing them out apart](../symptoms/2026-11-21-0714-one-shared-call-that-several-case-labels-reach-doesnt-back-writing-them-out-apart-so-a-form-cl-needs-that-way-is-a-lever.md) (aud14, #3675);
- data: [a global after a header constant, or among function statics, was a function static](../symptoms/2026-11-21-0714-a-file-scope-global-the-exe-puts-after-a-header-constant-or-among-function-statics-in-function-order-was-a-function-static.md) (datG),
  [a folded CVector constructor lands after the file's plain .data](../symptoms/2026-11-21-0714-cl-folds-an-inline-cvector-constructor-with-constant-arguments-into-data-after-the-files-plain-data.md) (datG);
- tools: [header inlines already have libGTASA's names, spellings and qualifiers](../symptoms/2026-11-21-0714-header-inlines-already-have-libgtasas-names-typedef-spellings-and-qualifiers-so-sweep-cpp-bodies-for-them.md) (hty),
  [check a merge changed no file main didn't touch](../symptoms/2026-11-21-0714-after-merging-origin-main-check-the-merge-changed-no-file-main-didnt-touch-as-a-stale-file-merge-reverts-silently.md) (aud14),
  [a one-line inline fools a brace-balance end search](../symptoms/2026-11-21-0714-a-one-line-inline-just-above-a-header-function-fools-a-brace-balance-end-search-so-map-both-ends-through-the-diff.md) (rsw3).

Extended rather than duplicated:

- 11-20-1317 (Camera's cost): pay8's re-measure. 518500 binds on "BUSTED" against TheText and TheCamera, both inside
  the precompiled header's stream, so a header symbol after them needs +54..+63 in all, against a pool of about 41
  (#2103 and #3622 stay blocked);
- 11-21-0444 (crO's predictor): cwpredict's ALL KEEP on #3676 matched cwprobe;
- 11-21-0531 (ConstructStatLine's lever): pay8's payment with FileLoader.h's two DWARF-only declarations;
- 11-21-0118 (file constants): HEAD_RANGE_MULT as the DWARF's `TweakFloat`, with Entity.h included for it (aud14);
- 11-21-0528 (un-stacked cases): now tagged #3675;
- 11-20-2202 (re-sweeps): rsw3's saturation, `remap.py` for the drifted rewrite table, and ldelta2's halves.

**Learned:** two of these are about where evidence stops rather than new forms. A line count with no code is not
evidence of a form, and a single tail in PC's bytes doesn't show how many copies the source had. And a merge can
change a file that nothing on main touched, so a merge needs a diff check of its own.

**Next:** envMatrixBuilding's function static rests on analogy (audit); specularLight's owner and the specialfx,
TimeCycle and Init_overlay data runs are unexamined (#2746); RsSetPresetView and its two siblings look flat in
libGTASA's rows (rsw3's leads).
