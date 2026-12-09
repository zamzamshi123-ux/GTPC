# 2026-11-20: symptoms from the window, name, local, prelude, retry and audit passes (doc7)

**Done:** went through the rules written down by the passes after doc6 (#3581): afx #3582, pay6 #3584, lnm3 #3585,
nol #3587, p3e #3588, rtg (no PR) and aud6 #3590. I checked each against docs/decompiling.md and docs/symptoms (crI's
four #3578 files among them), and wrote up the ones not covered from the result tables, the diffs and the measurements:

- [Camera.cpp binds under the real precompiled header](../symptoms/2026-11-20-1317-under-the-real-precompiled-header-camera-cpp-is-the-binding-count-fragile-unit-and-a-header-move-it-reads-costs-about-57.md) (pay6's fresh window table);
- [reordering within a header moved no fragile function](../symptoms/2026-11-20-1317-reordering-declarations-within-a-header-without-changing-the-count-moved-no-fragile-function-under-the-real-precompiled-header.md) (afx);
- [r15c's stack slot follows the declaration](../symptoms/2026-11-20-1318-under-r15c-a-locals-stack-slot-follows-its-declaration-so-a-name-swap-needs-the-declarations-swapped-too.md) and
  [a split vector copy has no location](../symptoms/2026-11-20-1318-r15c-drops-the-location-of-a-vector-copy-it-splits-into-registers-so-the-floats-location-lists-decide.md) (lnm3, GenerateOneRandomCar);
- [the `=` column tells `this->` from `Class::` and `(*this).`](../symptoms/2026-11-20-1318-a-parameter-that-shadows-a-member-is-written-this-arrow-member-and-the-equals-column-tells-the-spellings-apart.md) (lnm3, CRGBA);
- [unused plain locals are byte-neutral except in Camera.cpp](../symptoms/2026-11-20-1321-unused-plain-locals-are-byte-neutral-except-in-camera-cpp-where-a-declaration-moves-other-functions.md) and
  [a row on an unused local's declaration line backs its initialiser](../symptoms/2026-11-20-1321-a-row-on-an-unused-locals-declaration-line-fixes-the-declarators-length-and-backs-an-initialiser-call.md) (nol);
- ["redefinition" in a splice is a wrong overload pick](../symptoms/2026-11-20-1322-a-redefinition-error-in-a-splice-is-a-wrong-overload-pick-not-a-name-clash.md) and
  [SArray through an overlay](../symptoms/2026-11-20-1322-androids-sarray-takes-pcs-std-vector-calls-through-an-overlay-copy-whose-additions-sit-on-an-existing-line.md) (p3e);
- [`if (x) return TRUE; return FALSE;` in a case is a select](../symptoms/2026-11-20-1324-if-x-return-true-return-false-in-a-switch-case-is-a-select-under-cl-even-where-another-case-returns-true.md),
  [a break copy re-pairs other cross-jumps](../symptoms/2026-11-20-1324-a-break-that-adds-a-tail-copy-re-pairs-other-paths-cross-jumps.md) and
  [an initialiser's position isn't free across a loop](../symptoms/2026-11-20-1324-an-initialisers-position-isnt-free-across-a-loop.md) (rtg, D3D9RasterClearGeneric);
- [a DWARF name paired by use can hold the negation](../symptoms/2026-11-20-1326-a-dwarf-name-paired-by-use-can-hold-the-negation-of-pcs-variable.md),
  [a one-entry location list picks the form](../symptoms/2026-11-20-1326-a-one-entry-location-list-picks-between-if-else-init-then-if-and-assign-in-test-forms-with-the-same-rows.md) and
  [re-measure one swap, not Android's whole text](../symptoms/2026-11-20-1326-a-cl-needs-pcs-order-measured-against-androids-whole-text-can-be-wrong-for-one-swap.md) (aud6).

aud6's #3590 already corrects doc6's files (seven claims), so I left them alone, and no other existing claim needed a
correction.

**Learned:** most of tonight's rules are about which evidence decides when the obvious one doesn't. For a swap, an
r15c splice must move the declarations too; for a vector copy, the floats' location lists decide, not the vector's; for
an if/else against an assignment in the test, the number of entries in a list decides; for a name paired by use, the
flag's sense decides; for a recorded "cl needs ours", a fresh measurement of the one change decides. Under the real
precompiled header Camera.cpp has three points of room, so any header move that reaches it ahead of its keys costs
about 57.

**Decided:** not written:

- nol's Camera.cpp cross-function moves have no cause yet: crJ's research on them hasn't landed, so the file states what
  was seen and asks for a whole-file try-func in Camera.cpp;
- rtg's reading of ReportCollision's rows (an else-if's final compare on a later line's condition column, #3547) is an
  unmeasured lead in `fm/rtg-result.txt`, not a finding yet;
- p3e's per-function generated declarations and signature rewrites are kit details (`fm/p3e/README.txt`);
- crI's four files (#3578) are on main and are cited, not repeated.

**Next:** the folder has passed ~20 unfolded files again (since doc6's note), so a `foldsymptoms.py` run is due.
