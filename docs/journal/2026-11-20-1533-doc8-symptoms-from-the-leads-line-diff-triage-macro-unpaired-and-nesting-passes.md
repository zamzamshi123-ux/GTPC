# 2026-11-20: symptoms from the leads, line-diff triage, macro, unpaired and nesting passes (doc8)

**Done:** went through the rules written down by the passes after doc7 (#3595): lds #3591, nol2 #3592, lhd #3594,
lds2 #3598, mac #3599, unp #3601 and nst #3602. I checked each against docs/decompiling.md and docs/symptoms, and wrote
up the ones not covered from the result tables, the diffs and the measurements:

- locals: [a rowless global address load sits on its first use's row](../symptoms/2026-11-20-1524-a-rowless-load-of-a-globals-address-sits-on-its-first-uses-row.md) (lds),
  [`=K` at entry tells an initialiser from a default arm](../symptoms/2026-11-20-1524-an-equals-k-entry-at-a-locals-start-tells-t-r-equals-k-from-a-default-arms-r-equals-k.md) (lds, lds2),
  [a one-column declaration row with a global's load is a macro initialiser](../symptoms/2026-11-20-1524-a-declaration-row-at-the-initialisers-first-column-holding-a-globals-load-is-a-macro-initialiser.md) and
  [an unused local's scope from its block's address range](../symptoms/2026-11-20-1525-an-unused-locals-scope-is-the-lexical-block-whose-address-range-holds-its-lines-rows.md) (nol2);
- tools: [copy the compact exe over the reference after a failed build](../symptoms/2026-11-20-1525-after-a-failed-build-copy-the-compact-exe-over-build-gta-sa-original-exe-before-trusting-try-func.md) (nol2),
  [what the residual line-diff hunks are](../symptoms/2026-11-20-1526-most-line-diff-hunks-are-shared-mobile-or-pairing-noise-and-no-large-row-backed-class-is-left.md) (lhd, unp, nst, mac),
  [r15c's call_line and merged `ldrd` rows](../symptoms/2026-11-20-1529-r15c-puts-an-inlined-calls-call-line-where-the-call-starts-and-a-merged-ldrd-on-the-second-arguments-line.md) (lds2);
- order: [what cl keeps in source order](../symptoms/2026-11-20-1526-cl-keeps-the-source-order-of-same-value-tests-chained-assignments-constant-stores-and-an-x87-copys-store.md) (lhd, unp, nst) and
  [what moves free](../symptoms/2026-11-20-1528-a-default-arms-place-an-else-continue-an-else-if-and-a-statement-only-feeding-call-arguments-move-free-under-cl.md) (unp, nst);
- flow: [`== true` costs 3 bytes](../symptoms/2026-11-20-1528-equals-true-on-a-bool-calls-result-costs-3-bytes-under-cl.md) (lhd),
  [the early return's sense keeps the block order](../symptoms/2026-11-20-1528-cl-keeps-the-block-order-of-if-x-return-a-else-and-changes-it-for-the-inverted-form.md),
  [a one-case switch](../symptoms/2026-11-20-1528-a-one-case-switch-that-returns-is-if-x-ne-k-return-b-return-a-under-cl.md),
  [an if's last test on the condition's start](../symptoms/2026-11-20-1531-an-ifs-last-test-takes-the-row-of-the-conditions-start-which-tells-one-multi-line-if-from-nested-ifs.md) and
  [cl drops NULL tests on pointers already used](../symptoms/2026-11-20-1531-cl-drops-a-null-test-on-a-pointer-already-dereferenced-or-returned-on-so-libgtasas-extra-guards-are-free.md) (nst),
  [libGTASA's small-switch jump table is a chain on PC](../symptoms/2026-11-20-1530-libgtasas-jump-table-for-a-small-switch-is-a-compare-chain-on-pc-that-cl-wont-give-from-a-switch.md) (mac),
  [locals one block below a tested pointer, and const locals' entries, show an if block](../symptoms/2026-11-20-1531-locals-one-dwarf-block-below-a-tested-pointer-or-a-const-locals-location-entries-show-an-if-block.md) (lds2);
- calls: [PC's CPad::GetPad is out of line](../symptoms/2026-11-20-1530-pcs-cpad-getpad-is-out-of-line-so-libgtasas-inlined-getpad-0-accessor-costs-the-call.md) (mac).

**Learned:** the line-diff sweep has run out of mechanical classes. After subtracting what Android's text shares, mobile
code and pairing noise, what is left is structure that has to be read one function at a time: of nst's 75 functions,
29 changed, 17 already fit and 15 couldn't be decided. The structural rules that came out of reading it are mostly about where cl
13 is indifferent (arm order, `else continue`, NULL guards it folds) and where it isn't (same-value test order, chained
assignments, constant stores, the test's sense of an early return).

**Decided:** not written:

- a member access's column is the member name's, `if(` at depth d+1 against `if (` at depth d, a switch's compare at
  the `switch` keyword's column and a declaration line two lines above an inlined call's line are already in
  [11-20-0048](../symptoms/2026-11-20-0048-a-products-member-load-columns-give-its-operand-order.md),
  [11-16-1042](../symptoms/2026-11-16-1042-a-columns-depth-is-settled-by-a-neighbouring-call-and-a-loads-line-by-where-the-global-is-read.md),
  [11-20-1052](../symptoms/2026-11-20-1052-a-switchs-compare-chain-takes-the-switch-statements-column-an-if-chains-the-conditions.md) and
  [11-20-0709](../symptoms/2026-11-20-0709-a-dwarf-local-whose-declaration-line-has-no-row-and-no-inlined-call-was-declared-then-assigned-later.md)/[0710](../symptoms/2026-11-20-0710-an-inlined-calls-call-line-places-an-assignment-and-locals-on-one-declaration-line-are-one-declaration.md),
  so the new files cite them with the new examples;
- crJ's two #3596 files (the Camera.cpp count mechanism and LookBehind's CVector commute) are on main and are cited, not
  repeated;
- lds's seven "named constants" (DWARF plain locals that PC loads from `.data`) are a one-site result in #3591, and
  mac's held leads (Vehicle.cpp's RwObjectIdAssoc, player.h's m_Wanted) landed in lds3's #3604; the messages.cpp
  ruling is still open.

**Next:** the folder has passed ~20 unfolded files again (doc7 said so, and this adds 17), so a `foldsymptoms.py` run is
due.
