# 2026-11-22: symptoms from the statics, data, unspliced, leads, RW SDK, inline, brace, local and re-sweep passes (doc21)

**Done:** went through the rules found since doc20 that no symptoms file had yet: stc #3762, datM #3764, spl3 #3768,
lds10 #3769 (and its #3773 rename), rws #3771, inl #3772, brc #3775, loc #3776 and rsw5 (no PR). #3775 and #3776 had
both merged by the time this started, so the branch is origin/main at 85dc4753c and nothing needed merging. Each claim
was checked against that tree: the source lines and comments (Stats.cpp:1912-2064, Camera.cpp:851-876, text.cpp,
ControllerConfig.cpp:2541-2550 and controllerconfig.h:171/224, where the array has 17 entries, not spl3's 16,
VisibilityPlugins.cpp:232-236/285, gangwars.cpp:785-795, TimeCycle.cpp:388/519, Planes.cpp:262, streaming.cpp:3676,
Wanted.cpp:92, door.cpp:119, bamatrix.c:168, D3D9pipe.c:241, d3d9convrt.c:151), the renamed data rows (Stats.csv:142-168,
Planes.csv:28-35, Frontend_PC.csv:132-133, TaskAttack.csv:153, against #3775's diff) and the matched row behind rsw5's
GetTaskManager lead (carctrl.csv:58). lds10's call-column rule was checked with a probe compiled under Android's r15c:
`return g(1) + CClock::GetH() + p->m();` puts the three calls at :9, :16 (the qualifier) and :36 (the member name).

New files:

- flow: [an `else if (` condition is four columns past a nested `if (`](../symptoms/2026-11-22-0207-an-else-if-conditions-column-is-four-past-an-if-nested-one-tab-deeper-in-an-else-so-the-head-row-tells-the-two-chains-apart.md)
  (brc: CWanted::Update, CDoor::Process);
- calls: [a call's row column is the callee's first character](../symptoms/2026-11-22-0207-a-calls-row-column-is-the-callees-first-character-a-static-calls-class-qualifier-and-a-member-calls-member-name.md)
  (lds10, CalcColoursForPoint, with the probe);
- flow: [LLVM merges an early-out arm's step with the end-of-body step](../symptoms/2026-11-22-0207-llvm-merges-an-early-out-arms-loop-step-with-the-end-of-body-step-so-the-rows-cant-place-pcs-second-step.md)
  (lds10, RenderWeaponPedsForPC);
- calls: [VC6 and the SDK's macros](../symptoms/2026-11-22-0207-under-vc6-an-sdk-macros-integer-and-pointer-work-is-free-but-each-cast-it-adds-costs-a-count-number-and-its-brackets-or-store-order-change-the-code.md)
  (rws: integer/pointer free, a cast per count number, brackets and store order change code);
- locals: [unused DWARF locals in a loader mobile rewrote name PC's live ones](../symptoms/2026-11-22-0207-unused-dwarf-locals-in-a-loader-mobile-rewrote-name-pcs-live-counter-and-buffer-when-their-types-pick-them-out-one-to-one.md)
  (spl3, text.cpp's three loaders);
- loops: [a clearing for loop is memset's bytes](../symptoms/2026-11-22-0207-cl-13-compiles-a-for-loop-clearing-a-bool-array-member-to-the-same-bytes-as-memset-so-a-dwarf-counter-backs-the-loop.md)
  (spl3, UpdateJoyButtonState);
- tools: [a return-type fix changes the decorated name](../symptoms/2026-11-22-0207-a-return-type-fix-changes-the-decorated-name-so-check-config-matched-for-an-out-of-line-copy-before-making-it.md)
  (rsw5, GetTaskManager).

Extended rather than duplicated:

- 11-21-0240 (case indent): stc's braced cases and brc's rule that only a switch mixing +1 and plain cases backs braces;
- 11-21-0530 (statics in a brace-less case): landed with braces in #3762, rows renamed;
- 11-16-2352 (renumbered statics): how the scope number is spelt (a digit, then hex letters with `@`), and brc's
  else-if renames;
- 11-21-0118 (`.rdata` definition order): datM's Camera block, where only definitions crossing a key cost;
- 11-21-2238 (one-column MIN macro): lds10's sunk select in CreateAttackWave, a one-column macro;
- 11-19-2311 (inlined-call records): inl's wrappers, the same-file StopExtraColour, GetTimeElapsedInMilliseconds,
  GetStatus without HasModelLoaded, lds10's cbrGetDayNightBalanceParam;
- 11-21-0714 (const): loc's local sweep, with pointee const and the two DWARF consts PC writes;
- 11-21-1436 (never-compared functions): spl3's dwl.py, rsw5's six silently broken splices, remap2.py and line-diff's
  operator+= lookup after #3750's moves.

**Learned:** loc's own rule (typedef, top-level and pointee `const` are free on locals) was already the const file's
for parameters, so only its sweep and the mobile-const cases were new. The brace and else-if rules turned out to be
two uses of one fact: a block's braces and an `else if`'s nesting show only in the columns, and both renumber the
function statics after them.

**Decided:** the brief's "bool[16]" for UpdateJoyButtonState is written as the header has it, 17 entries. datM's
Camera comment says the TWOPLAYER_ block was read first. #3774 has since reordered Camera.cpp so that the block comes
ahead of every reader, so 0118's paragraph describes datM's tree and says the order has changed.
`link7.py --nonmatching --check` running with the devenv python stays out of the symptoms, because docs/workflow.md
already lists the command.

**Next:** leads these passes left. spl3: CMissionTextOffsets::Load's DWARF names need a rewrite of its byte loop, and
InitialiseGame's MultiPlayerMapDatFiles is static or local. inl: CCamera::Process's MakeAngleLessThan180 (Camera has
no upward room), and the ColModel operator delete draft's GetColModelPool. rsw5: the GetTaskManager return type
needs carctrl.csv:58 renamed, which is the maintainer's call. lds10: m_nMenuIndex needs a backed -2 or +62 payment in
Camera's stream.
