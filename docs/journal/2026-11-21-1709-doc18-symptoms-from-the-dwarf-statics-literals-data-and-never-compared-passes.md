# 2026-11-21: symptoms from the DWARF-statics, literals, data and never-compared passes (doc18)

**Done:** went through the rules found since doc17 (#3710): aud16 #3708, lds8 #3709, inv #3711, spl2 #3712, rvn #3713
and its follow-up, nol5 #3714, datL #3715, rvn2 #3716, aud17 #3717, and hlp #3718 (open while this was written; its
lines are cited from its branch). Each claim was checked against main at 54613fc2a: source lines, config rows, the
original exe's code for CalcColoursForPoint (5611d1-56124d), the odd-address `.data` rows, and `git log -L` in
Android's QuadTree.cpp.

New files:

- locals: [a no-location variable only on the concrete DIE is a static](../symptoms/2026-11-21-1655-a-no-location-variable-only-on-the-concrete-die-of-a-function-with-an-abstract-origin-is-a-static.md)
  (aud16, nol5's rule c);
- locals: [a function-level DIE on a line inside a nested block is a static](../symptoms/2026-11-21-1657-a-variable-die-owned-by-the-function-but-declared-on-a-line-inside-a-nested-block-is-a-static-so-read-each-blocks-own-rows.md)
  (lds8, nol5's block-range method, PedIK);
- locals: [an unused local's constant location is its initialiser](../symptoms/2026-11-21-1657-an-unused-locals-constant-dwarf-location-is-its-initialiser-when-nothing-else-assigns-it.md)
  (lds8's `fade`, nol5's six);
- tools: [`git log -L` Android's form and name the commit](../symptoms/2026-11-21-1657-when-a-form-rests-on-androids-text-git-log-l-it-name-the-commit-and-say-when-the-rows-cant-decide.md)
  (aud17, FindSector);
- floats: [identical bytes don't back a text; `*=` has one column](../symptoms/2026-11-21-1700-identical-bytes-under-both-compilers-dont-back-a-text-and-a-compound-times-equals-has-one-column-where-x-equals-e-times-k-has-two.md)
  (rvn's inv255 and its follow-up);
- locals: [ME, RV or byte-neutral, and try the local alone](../symptoms/2026-11-21-1701-a-never-compared-functions-missing-dwarf-local-is-mobile-code-a-form-pcs-bytes-rule-out-or-byte-neutral-so-try-the-local-alone.md)
  (rvn2);
- data: [a one-byte section can start at an odd address](../symptoms/2026-11-21-1701-a-one-byte-data-section-can-start-at-an-odd-address-so-a-byte-after-another-units-bool-can-be-the-next-units.md)
  (datL's 8a6161, backed by IKChain's 8d2bd2 after BoneNode's two bools).

Extended rather than duplicated:

- 11-20-0716 (what a static costs): inv's five never-written statics PC reads, and the converse (PlayerControlDucked's
  immediate, RV);
- 11-21-0836 (COMDAT literals): count a value's copies' readers (SHININESS_SCALE, fMinOtherPedVelSqr), and an invented
  extern on a shared `__real@` is a literal (gravity, fMinusOne);
- 11-20-1706 (a moved static's data row): where the static's own section lands, PedIK's split rows and aliases;
- 11-16-2352 (renumbered statics): moving a declaration renumbers it too (wobbleDepth `?1?` to `?GE@`);
- 11-21-1433 (parameterless DIE order): the jet pack's `offset` and the swim's `fxMults` weren't mobile statics (rvn);
- 11-21-1433 (unread runs): search all of libGTASA's globals (datL's four placements);
- 11-21-1436 (never-compared functions): spl2's prelude patterns, unsandboxed sweeps, multi-line `#define`s;
- 11-21-0117 (tag levers): a helper an old PR needed can go once the function is compared (ToCam);
- 11-19-2311 (inlined-call records): FromSubtract against `operator-`, the line a FromSubtract call takes, setters as a
  lead (hlp);
- 11-16-0931 (division by a constant): a named reciprocal local is the same multiply too;
- 11-20-0306 (unused bool const 1): points at the initialiser case.

**Learned:** decompiling.md's table row "a `fmul` by an odd reciprocal is likely a `/` in the source" holds for the
bytes but not for the text: rvn showed a named reciprocal local gives the same code, and only the columns chose. The
row is left for the next fold.

**Decided:** lds8's column rename (`XComponent` against `NewX`) and its CPickup::Update `ModelIndex` measurement stay in
the journal, as both are covered by the column and pointer-reload files already. spl2's for-init `ControllerTypes`
move landed in hlp and needs no file of its own.

**Next:** leads these passes left. rvn: CalcColoursForPoint's casts at column 2 and two-column multiplies (fits
neither text). rvn2: ProcessPlayerWeapon's byte-neutral `pHitPed`/`pReloadAnim`/`dotProd` and script13's `CharPos`,
rows unchecked. datL: 8a6161 `m_nMenuIndex` (script.h +2 in Camera and PedGroup), 8d21f8 and 8d2218 next to
PedFight's. aud17: FindSector's depth-3 nested returns.
