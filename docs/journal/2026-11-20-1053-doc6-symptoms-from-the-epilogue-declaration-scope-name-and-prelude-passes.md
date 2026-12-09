# 2026-11-20: symptoms from the epilogue, declaration, scope, name and prelude passes (doc6)

**Done:** went through the rules written down by the passes after doc5 (#3565): epi2 #3563, lps3 #3566, pay5 #3567,
dcl2 #3569, lnm #3570, epi3 #3571, lps4 #3572, p3d #3574, aud5 #3575, epi4 #3576,
and sta2 #3562 for whatever doc5 hadn't covered. I checked each against docs/decompiling.md and docs/symptoms, and wrote
up the ones not covered from the passes' result tables, the diffs and libGTASA's rows:

- [a DWARF local with a location means not every arm returns](../symptoms/2026-11-20-1048-a-dwarf-local-with-a-location-means-not-every-arm-returns-even-under-a-brace-epilogue.md) (epi2);
- [a brace epilogue after a block-scope destructor is the scope's end](../symptoms/2026-11-20-1048-a-brace-epilogue-right-after-a-block-scope-destructor-marks-the-scope-end-not-a-return-count.md) (epi2, epi4);
- [a bare block after an early-returning if was its else](../symptoms/2026-11-20-1048-a-bare-block-after-an-early-returning-if-was-the-ifs-else.md) (epi2);
- [a tail call on line 0 is two calls merged](../symptoms/2026-11-20-1048-a-tail-call-on-line-0-is-two-calls-merged-and-x-equals-call-return-x-keeps-the-epilogue-on-the-return-row.md) (epi3);
- [a merged select's row follows the test's orientation](../symptoms/2026-11-20-1048-a-merged-selects-row-follows-the-tests-orientation-and-cl-can-choose-the-orientation.md) (epi2, epi3, epi4);
- [a rowless declaration line isn't evidence alone; a `bl` row is](../symptoms/2026-11-20-1049-a-rowless-declaration-line-isnt-evidence-alone-a-calls-bl-row-on-a-later-line-is.md) (dcl2, aud5);
- [an assignment inside a condition](../symptoms/2026-11-20-1049-an-assignment-inside-a-condition-shows-as-the-call-line-and-the-compare-row-on-one-line.md) (dcl2);
- [the enclosing-block declaration rule, and 90 free scope moves](../symptoms/2026-11-20-1050-a-loop-variable-in-a-block-declared-before-the-header-was-declared-in-the-enclosing-block-and-scalar-scope-moves-are-free.md) (lps3, lps4);
- [a rename is byte-neutral unless it shadows a member](../symptoms/2026-11-20-1050-a-rename-is-byte-neutral-unless-the-new-name-shadows-a-member-or-global-the-body-uses.md) (lnm);
- [C1/D1 aliases of C2/D2 in clang's DWARF](../symptoms/2026-11-20-1050-clangs-dwarf-names-only-the-c2-d2-constructor-so-a-c1-d1-lookup-finds-no-subprogram.md) and
  [header inlines through a VFS overlay, 8-bit text through a body-scoped char macro](../symptoms/2026-11-20-1050-header-inlines-compare-through-a-vfs-overlay-of-androids-header-and-a-body-scoped-char-macro-keeps-8-bit-texts-columns.md) (p3d);
- [statics' addresses run in reverse order of first reference](../symptoms/2026-11-20-1051-function-local-statics-addresses-run-in-reverse-order-of-their-first-reference-in-pcs-code.md) (aud5; checked against the compact exe in all four functions, sta2's Main pairs among them);
- [a logical operator starting a continuation line](../symptoms/2026-11-20-1052-a-logical-operator-starting-a-continuation-line-takes-the-short-circuit-branchs-row-so-the-line-break-shows.md),
  [a float test's sense picks jp or je](../symptoms/2026-11-20-1052-cl-picks-between-row-fitting-forms-by-a-float-tests-sense-jp-or-je-after-test-ah-41h.md) and
  [a switch's compare chain at the switch's column](../symptoms/2026-11-20-1052-a-switchs-compare-chain-takes-the-switch-statements-column-an-if-chains-the-conditions.md) (epi4);
- [re-measure a blocked payment's cost on current main](../symptoms/2026-11-20-1052-re-measure-a-blocked-payments-cost-on-current-main-before-paying-it.md) (pay5).

I corrected one doc5 file: the statics-order file's ApplyFriction bullet now says that its address order is no
evidence for the names. aud5's #3575 had already corrected doc5's three other wrong claims (fBassVolume's zero-length
location entry, FireFixedMachineGuns' 39s, RpAnimBlendClump's attribution to rsw), so those files are left as they are.

**Learned:** most of these rules say when a reading of the rows or the DWARF fails, and what decides instead. A brace
epilogue can mean a destructor rather than several returns, or be outweighed by a located local. An empty declaration
line can be a shared load, and then a `bl` row or the DWARF block decides. A line-0 tail call is two calls. The address
order of statics only reflects cl's references. Where the rows can't choose between two forms, cl's bytes did:
a float test's sense, a select's orientation.

**Decided:** not written, as already covered:

- sta2's `static const int` folding, unused statics being free, and statics' separate `.data` sections: doc5's
  [11-20-0716](../symptoms/2026-11-20-0716-what-a-dwarf-function-local-static-costs-under-cl-13.md) and
  [11-20-0717](../symptoms/2026-11-20-0717-a-same-bytes-build-doesnt-test-function-local-statics-order-and-the-originals-isnt-declaration-order.md);
- the epilogue rule itself and the switch-at-keyword-column select:
  [11-19-1233](../symptoms/2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md),
  [11-14-0403](../symptoms/2026-11-14-0403-a-select-whose-row-is-at-a-keyword-column-is-a-switch.md) (cited from the new files);
- three candidates that crI's #3578, merged while this was being written, covers with cl's reasons: the dead
  `p = NULL;` that FollowPatrolRoute needs and r15c drops (epi3), in
  [11-20-1028's result-local ranges](../symptoms/2026-11-20-1028-a-result-locals-initialiser-holds-its-register-on-every-path-that-reaches-the-return-without-reassigning-it.md);
  ReadDirFile's assignment that can't move past `char tag[5] = ""` (dcl2), in
  [11-20-1028's address-taken initialisers](../symptoms/2026-11-20-1028-an-address-taken-locals-initialiser-stays-on-its-side-of-a-call.md);
  and pluginSpecMatStreamGetSizeCB's orientation (epi2), which the select-row file cites rather than repeats.

**Next:** the folder has passed ~20 unfolded files again, so a `foldsymptoms.py` run is due.
