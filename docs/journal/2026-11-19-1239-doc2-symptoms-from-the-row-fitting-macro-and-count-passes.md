# 2026-11-19: symptoms from the row-fitting, macro and count passes (doc2)

**Done:** went through the rules the agents wrote down for #3404 to #3434 (ld1-ld3, c403, c409, c4b, c4c, scp, mac2,
pad4, anm, stl), checked each against docs/decompiling.md and docs/symptoms, and wrote up the ones not covered from the
merged diffs and the passes' result tables:

- [Android's whole-function text changes the bytes where a narrow change keeps them](../symptoms/2026-11-19-1233-androids-whole-function-text-changes-the-bytes-where-a-narrow-change-toward-the-rows-keeps-them.md) (#3404, #3408, #3416, #3425);
- [a switch with one `return pSubTask;` needs a default to keep cl's compare tree](../symptoms/2026-11-19-1233-a-switch-whose-returns-are-one-return-psubtask-needs-a-default-to-keep-cls-compare-tree.md) (#3417, #3418, #3419; "room isn't evidence" is a note in it);
- [a ret row at the closing brace is a return per path](../symptoms/2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md) (#3417, #3425);
- [`else` alone on a line](../symptoms/2026-11-19-1233-an-if-at-the-previous-tests-column-two-lines-after-its-brace-is-else-alone-on-a-line.md) (#3425);
- [wrapped call arguments](../symptoms/2026-11-19-1233-two-products-a-fixed-distance-apart-on-one-row-and-more-on-the-next-are-wrapped-call-arguments.md) (#3425);
- [an assignment inside a call argument](../symptoms/2026-11-19-1233-a-one-column-call-statement-row-can-hold-an-assignment-inside-an-argument.md) (#3424);
- [`a || b` against `a != 0 || b != 0` columns](../symptoms/2026-11-19-1233-clangs-column-for-a-bare-or-is-the-or-and-each-not-equal-zero-moves-it.md) (#3424, #3431);
- [`x == false` where the row has no `!` column](../symptoms/2026-11-19-1233-a-test-with-no-not-column-in-libgtasas-row-is-x-equals-false.md) (#3416, #3417, #3425);
- [nested macro tokens at the outermost expansion's column](../symptoms/2026-11-19-1233-clang-puts-every-token-of-a-nested-macro-at-the-outermost-expansions-column.md) (#3432);
- [an inline's last use dropped takes its out-of-line copy](../symptoms/2026-11-19-1233-a-change-that-removes-an-inlines-last-use-in-a-file-drops-its-out-of-line-copy-even-where-it-was-inlined.md) (#3413, #3424);
- [an enum or static table moved into its DWARF function keeps the bytes](../symptoms/2026-11-19-1233-a-files-enum-or-static-table-moved-into-the-function-the-dwarf-puts-it-in-keeps-cl-13s-bytes.md) (#3413, #3422);
- [a pad's new count after a form change can be past the old range](../symptoms/2026-11-19-1233-a-pads-new-count-after-a-form-change-can-be-past-the-range-swept-before.md) (#3429; a file of its own,
  as the 11-19-0611 pad file would pass 300 words with it).

**Decided:** not written, as already covered:

- cl lays out an `if`'s arms in source order: [11-14-1140](../symptoms/2026-11-14-1140-both-exes-lay-out-the-then-arm-first.md)
  (the new file only adds the `== false` column);
- clang's line 0 for code merged from two identical arms (#3416): [11-14-0243](../symptoms/2026-11-14-0243-a-line-0-row-on-plain-code-is-two-copies-clang-hoisted-or-merged.md);
- `!(a < b)` against `a >= b` on floats (#3408): decompiling.md's `test ah, 5`/`jnp` rows (e.g. AddDamagedVehicleParticles);
- a 3-value switch as a sub chain and 4 values as a compare tree: [11-14-1103](../symptoms/2026-11-14-1103-cl13-lowers-a-small-switch-as-a-sub-chain-only-when-a-delta-is-1-or-2.md)
  (the CreateSubTask file cites it);
- AnimManager.h's count-fragile units and the count-not-order findings (#3428, #3434): m64's file in #3436
  (2026-11-19-1136) covers the mod-64 rule; anm's quoted addresses there were build.py file offsets, so none is repeated here;
- #3402's file-scope declarations not standing in for an unused-local pad: a note in #3406's
  [declaration-lines file](../symptoms/2026-11-19-0611-libgtasas-declaration-lines-place-a-renderware-files-statics-and-vc6s-numbers-follow.md).

**Next:** fold these with the rest when the folder next passes ~20 files.
