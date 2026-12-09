# 2026-11-21: symptoms from the TweakFloat, single-return, audit, type and leads passes (doc14)

**Done:** went through the rules written down since doc13 (#3668): stw #3665 (with its #3667 fix), uar #3666, aud13
#3669, typ #3670 and lds6 #3671. crP (#3672) and crO (#3673) wrote their own files: crO's count-window map is cited by
the ConstructStatLine file, not repeated.

New files:

- flow: [with one return after an all-break switch, write identical case tails once per label](../symptoms/2026-11-21-0528-with-one-return-after-an-all-break-switch-cl-keeps-the-originals-layout-only-when-identical-case-tails-are-written-once-per-label.md) (uar, lds6),
  [a class U arm can carry over an early return's inverted test](../symptoms/2026-11-21-0530-a-class-u-arm-made-from-an-early-return-can-carry-over-its-inverted-test-so-measure-androids-order-with-the-arm-as-an-else.md) (aud13),
  [an early return jumping straight to the one return was an empty arm before an `else if`](../symptoms/2026-11-21-0536-an-early-return-whose-test-jumps-straight-to-the-one-return-with-no-code-was-an-empty-arm-and-the-next-test-on-else-if-columns-its-else-if.md) (uar);
- calls: [a call per arm in PC's bytes rules out Android's single-call form](../symptoms/2026-11-21-0530-a-call-per-arm-in-pcs-bytes-rules-out-androids-single-call-form-even-where-libgtasas-rows-back-it.md) (uar, lds6);
- locals: [a same-value default store isn't always free under r15c](../symptoms/2026-11-21-0529-a-same-value-default-store-isnt-always-free-under-r15c-so-splice-each-class-u-arm.md) (uar),
  [a DWARF type of another underlying type must be compiled](../symptoms/2026-11-21-0532-a-dwarf-locals-type-of-another-underlying-type-must-be-compiled-bool8-for-bool-goes-either-way-and-int32-for-a-16-bit-compare-doesnt-fit.md) (typ);
- data: [cl 13 rejects an initialised static in a brace-less case](../symptoms/2026-11-21-0530-cl-13-rejects-an-initialised-static-in-a-brace-less-case-so-a-dwarf-with-statics-declared-inside-cases-is-mobiles-text-not-pcs.md) (stw);
- tools: [an in-class header inline's brace is at column 2](../symptoms/2026-11-21-0526-an-in-class-header-inlines-closing-brace-is-at-column-2-so-a-column-test-for-the-brace-reads-it-as-a-statement-epilogue.md) (uar),
  [a statement epilogue not on the last line can be the only return](../symptoms/2026-11-21-0526-a-statement-epilogue-not-on-the-functions-last-line-is-still-its-only-return-when-the-later-lines-are-a-same-file-inline.md) (uar),
  [a count-fragile function sees only the symbols ahead of it](../symptoms/2026-11-21-0531-a-count-fragile-function-sees-only-the-symbols-ahead-of-it-so-pads-after-it-do-nothing-and-moving-a-declaration-past-it-is-a-lever.md) (stw),
  [an asm data file starting at a data row is dead](../symptoms/2026-11-21-0531-an-asm-data-file-whose-start-address-has-a-config-data-row-is-dead-as-buildpy-never-links-it.md) (lds6).

Extended rather than duplicated:

- 11-21-0118: Stats.cpp's, TaskCarAccessories' and WeaponInfo's TweakFloats as statics before their users, and
  AEWaterCannonAudioEntity's plain `static float`s keeping `.data` definition order (stw);
- 11-21-0401 (typedef names): typ's 176 same-underlying respellings, all the same bytes;
- 11-21-0401 (zero global under /Yu): aud13's six more forms;
- 11-21-0403: the aligning spaces in PlaceObject and PlaceFurniture (aud13);
- 11-20-1028 (switch tails): GetFatAndMuscleModifier's class U arms measured, none gives it (stw);
- 11-21-0358: TaskGoTo.cpp's `g_PedIkDiffDot` before `g_VehicleAtRestSqr` at the DWARF's lines (lds6).

**Learned:** two of these correct earlier generalisations rather than add to them: a same-value store is not always
invisible to r15c (11-20-1028 had said it is), and stacked labels, not the single return, were what cl needed changed
in HitPedWithCar. Both were found by measuring each case instead of carrying a rule over.

**Next:** bHideStatUpdateMessages' FAKEMATCH (#3667) comment, which #3665's last merge dropped from Stats.cpp (main's
comment has the untagged wording), needs putting back; Sequence's `==` order and CanCopJoinPursuit's inverted test are
cl-needed orders with no tag or ruling yet; typ's 75 qualifier leads.
