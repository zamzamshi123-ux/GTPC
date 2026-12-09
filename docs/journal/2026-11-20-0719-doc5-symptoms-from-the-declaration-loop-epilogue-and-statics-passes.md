# 2026-11-20: symptoms from the declaration, loop, epilogue and statics passes (doc5)

**Done:** went through the rules the passes after doc4 (#3542) wrote down (bal #3554, lps #3555, sta #3557, rsw #3558,
epi #3559, dcl #3560, lps2 #3561, sta2 #3562, still open while this was written), checked each against
docs/decompiling.md and docs/symptoms, and wrote up the ones not covered, from the passes' result tables and the merged
diffs:

- [a DWARF local with an empty declaration line was declared, then assigned later](../symptoms/2026-11-20-0709-a-dwarf-local-whose-declaration-line-has-no-row-and-no-inlined-call-was-declared-then-assigned-later.md) (bal, dcl);
- [an inlined call's call_line places the assignment; locals on one line are one declaration](../symptoms/2026-11-20-0710-an-inlined-calls-call-line-places-an-assignment-and-locals-on-one-declaration-line-are-one-declaration.md) (dcl);
- [inlined `this` temporaries count by number, not place](../symptoms/2026-11-20-0710-inlined-this-temporaries-move-cl-13s-bytes-by-their-count-not-their-place.md) (bal);
- [a `for` whose step is a statement at the body's end was a `while`](../symptoms/2026-11-20-0711-a-for-whose-counter-step-is-a-statement-at-the-bodys-end-in-libgtasa-was-a-while-and-cl-takes-it.md) (lps);
- [a `for`-init declaration gets its own lexical block under r15c](../symptoms/2026-11-20-0711-r15c-gives-a-for-init-declaration-its-own-lexical-block-so-a-function-level-loop-variable-was-declared-before-the-loop.md) (lps2);
- [the epilogue row doesn't count returns for an aggregate return](../symptoms/2026-11-20-0711-the-epilogue-row-doesnt-count-returns-for-an-aggregate-returned-by-value.md) (epi);
- [a frameless leaf function's ret often has no epilogue row](../symptoms/2026-11-20-0711-a-frameless-leaf-functions-ret-often-has-no-epilogue-row-of-its-own.md) (epi);
- [GVN merges per-arm readnone maths calls on the first arm's line](../symptoms/2026-11-20-0711-clang-merges-per-arm-readnone-maths-calls-into-one-on-the-first-arms-line.md) (epi);
- [cl 13's same bytes for a returned comparison and if/return TRUE/FALSE](../symptoms/2026-11-20-0714-cl-13-gives-the-same-bytes-for-a-returned-comparison-and-if-return-true-false.md) (epi);
- [a no-location variable before the parameters is a function-local static](../symptoms/2026-11-20-0715-a-no-location-dwarf-variable-listed-before-the-parameters-is-a-function-local-static-whose-scope-the-dwarf-cant-show.md) (aud4's #3549 rule, sta, sta2);
- [what a DWARF function-local static costs under cl 13](../symptoms/2026-11-20-0716-what-a-dwarf-function-local-static-costs-under-cl-13.md) (sta, sta2);
- [a same-bytes build doesn't test statics' order](../symptoms/2026-11-20-0717-a-same-bytes-build-doesnt-test-function-local-statics-order-and-the-originals-isnt-declaration-order.md) (sta, sta2);
- [one splice compile for the four DWARF sweeps, deltas keyed on libGTASA's lines](../symptoms/2026-11-20-0717-one-splice-compile-serves-all-four-dwarf-sweeps-and-a-re-sweep-keys-its-deltas-on-libgtasas-lines.md) (rsw);
- [an empty location list backs a declaration, not Android's store](../symptoms/2026-11-20-0717-an-empty-location-list-backs-a-declaration-but-contradicts-a-store-androids-text-adds.md) (rsw).

**Learned:** the passes' rules mostly say what *not* to read from the DWARF and rows: an epilogue row says nothing for
an aggregate return or a frameless leaf, a lone inlined maths call may be several merged, a static's DIE says nothing
about its block, and a matching build says nothing about statics' order. The other half says the forms are free under
cl: 79 split declarations, 15 getters' return forms and the unused or `const int` statics all kept the bytes, so most
of these are text changes the DWARF backs, not count levers. The two exceptions are the ones that pay a tag: an assigned
aggregate's extra `$T` (ScanForCrimes, WindowRespondsToExplosion) and the count of inlined `this` temporaries
(CGarage::Update).

**Decided:** not written, as already covered:

- the epilogue rule itself (one return: its own row; several: the closing brace, column 1):
  [11-19-1233](../symptoms/2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md);
  CEntity::GetColModel's two ifs (sta) follow from it and from
  [two if rows at one column](../symptoms/2026-11-20-0136-two-if-rows-at-one-column-and-a-ret-at-the-brace-are-returning-ifs.md);
- r15c's header `++` at its column, a single body step on its own line, a step-less `for` reading as a `while` (lps's
  reading rule): [11-20-0415](../symptoms/2026-11-20-0415-a-loop-step-at-the-keywords-column-is-two-body-steps-merged-not-a-header-increment.md);
  the new file is lps's tree-wide outcome and cl's verdict;
- an assigned aggregate costing one front-end `$T`: crG's
  [11-20-0248](../symptoms/2026-11-20-0248-address-taken-locals-share-a-slot-only-across-sibling-scopes-and-an-aggregate-assigned-costs-one-temporary.md),
  cited from the declared-then-assigned file;
- cl 13 reading a never-written non-const static from memory:
  [11-13-1009](../symptoms/2026-11-13-1009-a-literal-where-the-original-reads-a-writable-float-is-a-static.md), cited from the
  statics' costs file;
- DWARF unused locals, `const 0` initialisers and for-init moves being byte-neutral (rsw): the earlier location-list
  and unused-local files (11-15-1519, 11-20-0044, 11-20-0306's const-1 bool).

Not written as findings, since nothing landed: lps2's pointer walk (`while ((pList = pList->pNext) != NULL)`), where
every r15c spelling that starts from `m_list.pNext` rotates the loop to 56 bytes against libGTASA's 44, and Android's
44-byte text has other rows; the details are in lps2's release comment on #3403.

**Next:** fold these with the rest when the folder next passes ~20 files.
