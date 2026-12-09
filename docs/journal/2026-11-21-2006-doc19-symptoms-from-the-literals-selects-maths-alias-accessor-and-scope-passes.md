# 2026-11-21: symptoms from the literals, selects, maths, alias-row, accessor and scope passes (doc19)

**Done:** went through the rules found since doc18 that no symptoms file had yet: lit #3722, lds9 #3723, mth #3730,
sel #3732, als #3733 and its follow-up #3743, set #3742, and scp #3746 (merged as 604ac6724 while this was written, with
the same source as the branch cited). Each claim was checked against main at 604ac6724: source lines and
comments, config/aliases, config/data and config/matched rows, build.py's `ready_object`, and lds9's saved libGTASA
rows for FindSector (278:4 four lines after the test at 274).

New files:

- flow: [a select's row and column give its source shape](../symptoms/2026-11-21-1958-a-selects-row-and-column-give-the-source-shape-ternary-if-else-braced-or-not-init-then-if-or-switch.md)
  (lds9's braced returns and sel's table of r15c placements, with StartFrenzy's switch);
- calls: [expand MIN/MAX before counting helper records](../symptoms/2026-11-21-1958-expand-min-and-max-before-counting-a-functions-inlined-helper-records-as-a-macro-names-each-argument-twice.md)
  (mth, SetupSuspensionLines, and Camera's CMaths RV notes);
- floats: [a Sqrt record with no Magnitude record is a 2D sum](../symptoms/2026-11-21-1958-a-sqrt-record-with-no-magnitude-record-and-no-row-for-z-is-a-2d-sum-written-out.md)
  (GrabPhone; the boats' Magnitude the other way);
- floats: [a predicated store of 0.0 is a conditional zero store](../symptoms/2026-11-21-1958-a-predicated-store-of-0-0-with-no-record-is-a-conditional-zero-store-so-libgtasas-dist2d-zeroes-z-and-calls-magnitude.md)
  (World's two Dist2D sector lists, RV);
- tools: [an alias row is used only through a relocation in a kept section](../symptoms/2026-11-21-1958-an-alias-row-is-used-only-when-a-relocation-in-a-kept-section-names-it-and-each-data-placement-leaves-its-units-local-rows-stale.md)
  (als; re-run its stale.py after each #2746 placement);
- tools: [alias rows that must stay](../symptoms/2026-11-21-1958-alias-rows-that-must-stay-though-their-unit-doesnt-use-them-contested-names-a-librarys-string-and-constants-into-another-units-data.md)
  (contested names, LIBCMT's `(null)`, constants, and the data rows `record()` re-adds);
- locals: [reordering plain declarations is byte-neutral](../symptoms/2026-11-21-1958-reordering-plain-local-declarations-is-byte-neutral-under-cl-13-so-declare-where-the-dwarf-does-and-leave-the-assignment-in-place.md)
  (scp; the two initialiser swaps and watercannon's `= false`).

Extended rather than duplicated:

- 11-21-0836 (COMDAT literals): a named constant is always the unit's own copy, so lit's sweep by address is complete,
  and TaskAttack's 86d9c0 converse;
- 11-19-2311 (`const_value` through a jump table): outside a table, a splice can show it contradicts our text
  (FindSector's `ChildIndex`);
- 11-19-2311 (the splice test): indent candidates with tabs and compare absolute columns;
- 11-16-2352 (renumbered statics): a block ahead of a placed static stops build.py on its data row (UpdateWheelMatrix);
- 11-19-2311 (inlined-call records): set's GetType and GetRandomNumber sites, `switch (GetType())` measured, counts as
  lower bounds, and the GetAnimSequences case re-measured;
- 11-20-1708 (sister columns): a sister's plain assignment tells `x = ...` from a declaration with an initialiser.

**Learned:** the GetAnimSequences case set re-measured was already in the inlined-records file from inl's pass, so
only the measurement was added. The `const_value` rule lds9 found reads as the opposite of loc's (#3492) jump-table
case; both hold, and the splice decides between them, so it went into loc's file rather than a new one.

**Decided:** lds9's byte-neutral DWARF locals (pHitPed, pReloadAnim, dotProd, CharPos) and the PedPoolIndex
initialiser are covered by the column and declaration-line files already, so they stay in the journal. als's 25
name-mismatch rows are listed only as leads, in the must-stay file.

**Next:** leads these passes left. sel: UpdateWheelMatrix's fAckermanSteer with its two data rows renamed,
RenderWeaponPedsForPC's switch shape, and the six select columns no ternary fits. als: the 25 name or type mismatches
(clouds' specularLight, Floater's fx pointers, PC_Scratch, miGrassplant), and a tools/ change so `record()` stops
re-adding data aliases. set: the converse accessor counts. scp: SlideDoorOpen/Closed's brace kind.
