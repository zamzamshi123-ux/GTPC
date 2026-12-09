# 2026-11-22: symptoms from the dwl, aud21, blk, pad, hdd, aud22, lds12, mem and ext passes (doc23)

**Done:** wrote up the rules found since doc22 that no symptoms file had: dwl #3788, aud21 #3789, blk #3792 (open) and
its follow-up, pad (no PR), hdd #3794, aud22 #3798, lds12 #3799, mem #3801 and ext #3802. All but #3792 had merged, so
the branch is origin/main at 0276c70aa and nothing else needed merging. Claims were checked against that tree and
libGTASA's DWARF (nol5's `dw.pickle`): CPatrolRoute::Reverse's block (b 324 with a location before a 320 without),
CEntityScanner's C2 DIE, particleProduceFootSplash's abstract DIE, the declaration parameters' names, and the source
lines cited (Route.h, PedIntelligence.h, Ped.cpp, CustomCarPlateMgr.cpp, CustomRoadsignMgr.cpp, carctrl.cpp:4430,
script7.cpp:646 against Android's :646, glass.h, VehicleAnimGroupData.h, TaskSeekEntity.cpp:355-365, Init_overlay.cpp).
Two of dwl's rules were tested by compiling Android's text with r15c (`fm/vdep/acc.sh`; outputs in
`~/.cache/gtasa-pc/fm/doc23/`).

New files:

- locals: [clang puts a constructor's or destructor's body in a block of its own](../symptoms/2026-11-22-1124-clang-puts-a-constructors-or-destructors-body-in-a-lexical-block-of-its-own-so-a-local-in-that-block-was-declared-at-function-scope.md)
  (dwl; 0 of 182 C2/D2 DIEs have a top-level variable, and Android's CEntityScanner gives the same block under r15c);
- locals: [an inline-only DIE keeps its locals' scope depth](../symptoms/2026-11-22-1124-an-inline-only-dwarf-subprogram-keeps-its-locals-scope-depth-under-r15c-so-a-flat-abstract-tree-is-the-originals-text.md)
  (corrects dwl's triage of particleProduceFootSplash);
- tools: [an in-function pad moves its own C2 numbers and its locals count for later functions](../symptoms/2026-11-22-1124-an-in-function-pad-moves-its-own-functions-c2-numbers-and-its-locals-also-count-for-the-later-functions-of-the-unit.md)
  (pad, #2104);
- game: [an inlined call our text lacks can be a mobile statement](../symptoms/2026-11-22-1124-a-libgtasa-inlined-call-our-text-lacks-can-be-a-statement-mobile-added-so-check-pcs-bytes-before-calling-it-a-payment.md)
  (pad, COMMAND_CREATE_SWAT_ROPE);
- tools: [a header-inline local costs a symbol in every reader](../symptoms/2026-11-22-1124-a-local-in-a-header-inline-costs-one-count-symbol-in-every-unit-that-reads-the-header-called-or-not.md)
  (lds12, glass.h and VehicleAnimGroupData.h);
- flow: [a DWARF block under an `if` doesn't brace PC's body against the early-return layout](../symptoms/2026-11-22-1124-a-dwarf-block-under-an-if-doesnt-brace-pcs-body-when-the-exe-has-the-early-return-layout.md)
  (aud21's lead, lds12's measurement).

Extended rather than duplicated:

- 11-21-1433 (DIE order): order checks read `decl_line` (dwl, CPatrolRoute::Reverse);
- 11-15-2326 (a global's local copy): the copy is free without pressure (dwl, drawPlateTextEE);
- 11-21-0444 (cwpredict): blk's +44-predicted/+4-measured classes and 0-predicted/+2-measured enumerators, ext's -1;
- 11-20-1052 (re-measure on main): aud22's room tables on one base and with/without attribution, aud21's line cites;
- 11-21-0714 (const and declaration DIEs): hdd's sweep, no parameter names in declaration DIEs, no declaration DIE for
  a free function its unit defines;
- 11-22-0402 (dropped-member classes): mem's pad-to-one-member costs 0, each extra member 1;
- 11-22-0402 (extern count keys): ext's redeclaration cost (1 plus parameters) and Camera's 33 externs.

**Learned:** dwl's "abstract DIEs keep names and lines but not scope depth" doesn't hold for its own example. r15c
gives Android's particleProduceFootSplash an abstract DIE with the `if` block, so libGTASA's flat tree is the
original's text, and the new file says so. Its constructor rule does hold, checked the same way. dwl's "DIE order
isn't declaration order" is nol4's group order (located locals before no-location ones), so it went into nol4's file.

**Decided:** pad's two rules are two files: the inline-record check is a general method, not only for pads. The
FollowLeaderAnyMeans file is a new flow file pointing at the folded 11-14-0233 rather than an edit to a folded file.
`foldsymptoms.py --dry-run` still refuses over the seven older files doc22 listed (11-16-1512 to 11-21-0254), none of
this pass's.

**Next:** a source pass on particleProduceFootSplash (5e3630) with an early `if (!ThePed->GetIsOnScreen()) return;`
and its three locals at function scope, as libGTASA's abstract DIE has them. dwl's other untested claim, that a fully
unrolled or folded loop loses its block, wasn't checked here.
