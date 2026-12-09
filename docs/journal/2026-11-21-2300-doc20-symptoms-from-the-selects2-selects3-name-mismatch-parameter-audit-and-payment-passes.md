# 2026-11-21: symptoms from the selects 2 and 3, name-mismatch, parameter, audit and payment passes (doc20)

**Done:** went through the rules found since doc19 that no symptoms file had yet: sel2 #3747, rvn3 #3753, nmx #3754,
sel3 #3755, prm #3758 and its follow-up, pay11 (no PR; its work landed in #3756) and aud19 #3761. #3761 merged as
63d3efa38 while this was written, and the branch has it. Each claim was checked against main at 63d3efa38: the source
lines and comments, config/data's renamed static rows (Automobile.csv:52-53 `?EA@`, VisibilityPlugins.csv:5-7 `?BC@`
and `?P@` against 604ac6724's `?P@` and `?M@`), Android's headers for the payments (roadblocks.h:40,
ModelIndices.h:158, loadingscreen.h:43/46, cheat.h:85/102/131) and its PC_Scratch indices, libGTASA's DWARF for
CCustomBuildingDNPipeline's accessibility, nmx's kept Collision.obj (`gTopSphereCastTest` at 0x55) and build log, and
rvn3's merge 9f64fd68c (its tree is its first parent's).

New files:

- flow: [an add, a compare and a select at one column are a MIN macro](../symptoms/2026-11-21-2238-an-add-a-compare-and-a-select-all-at-one-column-are-a-min-macro-not-a-ternary.md)
  (fx's three wheel functions, ServiceLoadingTune);
- locals: [a dead store's dropped value is invented](../symptoms/2026-11-21-2238-a-dead-stores-value-that-both-compilers-drop-is-invented-even-where-the-rows-back-the-store.md)
  (PlayerControlFighter, #3759);
- tools: [try-func doesn't check a data section's size or layout](../symptoms/2026-11-21-2238-try-func-doesnt-check-a-data-sections-size-or-where-a-global-lands-in-it-so-read-the-kept-object.md)
  (gTopSphereCastTest; `--keep` and `llvm-objdump -t`);
- data: [Android's indices equal to PC's byte offsets mean the element type changed](../symptoms/2026-11-21-2238-androids-indices-into-a-shared-buffer-that-equal-pcs-byte-offsets-mean-its-element-type-changed-not-its-count.md)
  (PC_Scratch).

Extended rather than duplicated:

- 11-21-1958 (select rows): eight more table rows from sel2 and sel3 (computed arms, the dead-store case, NULL-first
  braced pointers, a lone case, `return (p)`, the two bracketed `+=` forms, a macro), the landed functions, and the
  stale "wasn't landed" and lead text for fAckermanSteer, RenderWeaponPedsForPC and sel's leads replaced;
- 11-16-2352 (renumbered statics): fAckermanSteer landed with `?EA@`, and an unbraced if/else renumbers them too;
- 11-20-1342 (zero-initialised globals): after a file static as well (gTopSphereCastTest);
- 11-21-1650 (header-pool): a removal from a precompiled-header header is -1 everywhere, so pay it in place
  (sprite2d.h, miGrassplant/MI_RHYMESBOOK, #3756's GenerateFile), with pay11's spare payments and rooms;
- 11-21-0401 (accessibility): a class member without the attribute is private, and the `@@2`/`@@0` names;
- 11-21-0714 (const parameters): prm's full sweep, its typedef respellings and the header rename;
- 11-21-0714 (merge check): a squash conflicting with a head the branch already merged (rvn3).

**Learned:** the brief's prm rule (const and typedef spelling are free, a header rename costs 0) was already in the
const and parameter-names files. Only prm's sweep and its results were new, so they went into the const file.
nmx's .bss rule is 11-20-1342's zero-initialised order seen across a file static, so it went there, and the
try-func blind spot got its own file. The bracket rule also explains AffectsPed and IsDriver, which sel2 left
unchanged as consistent.

**Decided:** sel2's per-function forms that the rows can't decide (GetFilename's else, FindPedFrameFromNameCB's
`!= NULL`, WeaponReload's else layout) are source comments since rvn3, so they stay out of the symptoms. pay11's
spare payments are listed as measurements, not things to land.

**Next:** leads these passes left. sel3: gangwars CreateAttackWave 898:10 (every splice gives line 0). aud19:
`uint8 PC_Scratch[16384]` with Android's indices (CollisionPlugin needs another spelling), PopCycle reading through
`cbrGetDayNightBalanceParam()`. rvn3's two leads (Stats GetFatAndMuscleModifier's braced cases, QuadTree
FindSector(CRect)'s line 298) landed in stc #3762 while this was written.
