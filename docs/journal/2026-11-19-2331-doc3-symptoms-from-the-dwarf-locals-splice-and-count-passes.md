# 2026-11-19: symptoms from the DWARF-locals, splice and count passes (doc3)

**Done:** went through the rules the agents wrote down for #3442 to #3507 (nam, m65, rr3, mac4, inv, dep, cam, reg,
v2820, reg2, inv2, vdep, cam2, spl, spl2, mcol, inl2, inl, spl3, lds, arg, loc, loc2, loc3, dwt, pay), checked each
against docs/decompiling.md and docs/symptoms (today's files from both fleets included), and wrote up the ones not
covered from the merged diffs and the passes' result tables:

- [a column that stays put whatever the depth is mixed whitespace](../symptoms/2026-11-19-2311-a-column-that-stays-put-whatever-the-blocks-depth-is-the-lines-own-mixed-whitespace.md) (#3454, #3457, #3465);
- [a region a tab deeper than Android's is one wrapping block](../symptoms/2026-11-19-2311-a-region-a-tab-deeper-than-androids-text-is-one-wrapping-block-not-a-code-less-level.md) (#3445, #3453, #3457; `if(`/`if (` in one file, LLVM dropping a block-only block);
- [the splice test](../symptoms/2026-11-19-2311-the-splice-test-compiles-one-candidate-at-a-time-in-androids-file-and-reads-code-rows-and-dwarf.md) (#3457, #3461, #3465, #3480);
- [merged identical copies drop their block's locals](../symptoms/2026-11-19-2311-merged-identical-copies-drop-their-blocks-locals-so-a-block-scoped-dwarf-local-rules-out-a-duplicated-path.md) (#3480);
- [inlined-call records name the helper; none for an accessor is a direct read](../symptoms/2026-11-19-2311-libgtasas-inlined-call-records-name-the-helper-the-original-called-and-none-for-an-accessor-is-a-direct-read.md) (#3465, #3478, #3479);
- [argument order from the kinds of inlined parameters' locations](../symptoms/2026-11-19-2311-an-inlined-calls-parameter-locations-give-the-argument-order-by-their-kinds.md) (#3482, #3490);
- [a DWARF local with no location was folded into a later use](../symptoms/2026-11-19-2311-a-dwarf-local-with-no-location-though-its-value-is-plain-was-folded-into-a-later-use.md) (#3482);
- [a const_value on a local assigned in switch arms can be a jump table](../symptoms/2026-11-19-2311-a-const-value-on-a-local-assigned-in-switch-arms-can-still-be-assign-and-break-through-a-jump-table.md) (#3492; qualifies decompiling.md's line-0 note on `DW_AT_const_value`);
- [invented locals against the DWARF](../symptoms/2026-11-19-2311-invented-locals-against-the-dwarf-half-go-renames-are-free-and-a-scalars-scope-is-free-where-a-cvectors-isnt.md) (#3492, #3494, #3497);
- [a pointer-member call at the statement's column is a macro](../symptoms/2026-11-19-2311-a-pointer-member-call-at-the-statements-column-is-a-macro-at-the-methods-column-a-plain-call.md) (#3446, #3466, #3482);
- [a macro's cast reaches only the fragile functions after it](../symptoms/2026-11-19-2311-a-macros-cast-is-one-symbol-from-its-site-on-so-it-reaches-only-the-fragile-functions-after-it.md) (#3449, #3459; the dead test of a pointer just found NULL is a note in it);
- [a count payment is a declaration the DWARF has and no unit defines](../symptoms/2026-11-19-2311-a-count-payment-is-a-declaration-libgtasas-dwarf-has-and-no-libgtasa-unit-defines.md) (#3507);
- [a class-scope anonymous enum](../symptoms/2026-11-19-2311-a-family-the-dwarf-seems-not-to-name-can-be-a-class-scope-anonymous-enum.md) (#3448, #3456);
- [cl folds a float constant expression in double](../symptoms/2026-11-19-2311-cl-folds-a-float-constant-expression-passed-to-cos-in-double-a-float-local-rounds-it.md) (#3505);
- and a DriveFireTruck bullet (#3461: r15c gives the return's row the epilogue only with a single return) added to
  [the ret-row file](../symptoms/2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md),
  which already had the rule.

**Decided:** not written, as already covered:

- il-dump's costs (#3448) and a header edit measured at its own place (#3444): [11-19-1136](../symptoms/2026-11-19-1136-count-fragile-functions-follow-a-units-total-new-symbols-mod-64.md),
  [11-19-1947](../symptoms/2026-11-19-1947-the-count-is-c1xxs-symbol-serial-a-pch-keeps-it-and-androids-headers-cant-give-the-originals.md)
  and decompiling.md's "A header edit isn't a top-of-file shift". The two disagree on a member function's parameters
  (inv: 1 per NAMED parameter; cnt: 1 per parameter, named or not); not settled here;
- an unused static data member's declaration counting (#3442): 11-19-1947 (a static data member 2);
- a static local's scope number renamed by a block or a macro's braces (#3449, #3453):
  [11-16-2352](../symptoms/2026-11-16-2352-a-new-block-renumbers-a-functions-static-locals-and-only-the-full-link-sees-it.md);
- DWARF block locals turning an early return back into an `if` block (#3505):
  [11-14-0233](../symptoms/2026-11-14-0233-a-dwarf-lexical-block-round-the-rest-of-a-body-is-an-if-not-an-early-return.md);
- a temporary held by an existing DWARF local (#3497): [11-14-0434](../symptoms/2026-11-14-0434-a-local-the-asm-needs-can-be-the-dwarfs-under-another-name-or-place.md)
  (an example is in the invented-locals file);
- a dead or folded test having no row (#3459, #3465): decompiling.md's "Lines with no rows" and
  [11-14-1326](../symptoms/2026-11-14-1326-row-less-lines-between-two-rows-can-hold-a-test-clang-proves-false.md);
- one-tab-deeper bodies backing a code-less level (#3445's rule): retracted by #3453, which the wrapping-block file
  describes;
- a ternary split into a one-column test row and a call row 3 lines down as a brace-less if/else (#3445, #3450): the
  splice file gives the r15c check that backed those sites; their columns are decompiling.md's `if` columns.

**Next:** fold these with the rest when the folder next passes ~20 files.
