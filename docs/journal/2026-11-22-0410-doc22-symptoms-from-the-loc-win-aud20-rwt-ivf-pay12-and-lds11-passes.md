# 2026-11-22: symptoms from the loc, win, aud20, rwt, ivf, pay12 and lds11 passes (doc22)

**Done:** went through the rules found since doc21 that no symptoms file had yet: loc #3776, win #3779, aud20 #3780,
rwt #3783, ivf #3784, pay12 #3786 and lds11 #3787. #3787 had merged by the time this started, so the branch is
origin/main at a7128f7c6 and nothing else needed merging. Each claim was checked against that tree: baclump.c:13-39,
141-151, 314-335 and its 1825-1855 notes, with #2663's thread for the pad's history (12 externs in #2669, 5 in #3236,
none but the free lists' place in #3402); skind3d9.c:70-170 and rwt's block variant; Frontend.h:140-202; Camera.cpp
(the moved definitions at 600/644/667, gHCM at 7513, Process at 14563 with TempBeta at 14688 and 14798-14799) against
#3786's diff and pay12's cwbase log, which gives gHCM's old key site as camera.cpp:1427 (decl); the count comments win
named (Stats.cpp:48-55 (at e0e176ca8) and the others); and lds11's diff (VehicleAnimGroupData.cpp:93,
RpAnimBlendClump.cpp:156, PedGeometryAnalyser.cpp:96-97, FileLoader.cpp:920, Frontend_PC.cpp:1032, the
CustomPipeRenderCBs' counters). The column counts for `const int k(`, `k = (int)` and `const int32 numBones = ` were
checked by hand.

New files:

- tools: [VC6's symbol count includes type declarations](../symptoms/2026-11-22-0402-vc6s-symbol-count-includes-type-declarations-so-check-the-dwarf-for-types-our-file-merged-before-calling-a-placement-count-blocked.md)
  (rwt, RpClumpClone's two extension types);
- calls: [a VC6 inline helper whose only job is a local's scope is a bare block](../symptoms/2026-11-22-0402-under-vc6-an-inline-helper-whose-only-job-is-a-locals-scope-gives-the-same-bytes-as-a-bare-block-with-that-local.md)
  (rwt, #2547's 7c78a0 helper);
- classes: [a mobile class that drops members keeps its neighbours' order](../symptoms/2026-11-22-0402-a-mobile-class-that-drops-a-run-of-members-keeps-its-neighbours-order-so-a-placeholder-beside-a-named-member-used-as-androids-text-uses-the-dwarf-name-takes-it.md)
  (ivf, five CMenuManager members);
- tools: [an extern that only gives a global its number early is an unbacked count key](../symptoms/2026-11-22-0402-an-extern-that-only-gives-a-global-its-symbol-number-early-is-an-unbacked-count-key-so-check-cwbases-decl-site-and-removing-it-is-a-fix.md)
  (pay12, gHCM and #3622).

Extended rather than duplicated:

- 11-21-0531 (a fragile function sees only what's ahead of it): pay12's zero cost below every key after #3774's
  reorder;
- 11-21-0532 (DWARF types of another underlying type): lds11's byte-neutral pointer, reference, enum and char-array
  types, and the `RwUInt16` counter that isn't;
- 11-22-0207 (a call's row column): lds11's float-to-int conversion row at the callee's column;
- 11-20-1052 (re-measure on current main; aud15's comment rule): win's base naming and the comments it found stale or
  unmeasurable;
- 11-21-0714 (const): lds11's two merged const declarations and aud20's header-declaration sweep lead;
- 11-20-1814 (extern then a later definition): a pointer to the new extern file.

**Learned:** two of the brief's rules were already written down. doc21 had put loc's "a DWARF const that PC writes is
mobile's form" into 11-21-0714's local-sweep paragraph. aud20's "a declaration's spelling isn't always its
definition's, check the declaration DIE" was already in the same file's parameter-sweep paragraph. Neither got a file
of its own. rwt's "5-declaration pad" in the brief was the pad of an earlier stage (#3236). At rwt's start the shortfall
was 3 declarations beside the setters (dpl's #3402 notes), and the file says so.

**Decided:** the type-count file is under tools with the other count-window files, not data. It mentions that cl 13
counts a struct as well (crB's `struct S` costs 8), so it isn't read as VC6-only. The bare-block file says the block
is as unbacked as the helper, as rwt found, so it doesn't read as a fix for #2547. `foldsymptoms.py --dry-run` refuses
over seven older files with no **Symptom:**/**Try:** pair (11-16-1512 to 11-21-0254), but none of this pass's files.

**Next:** leads these passes left. aud20: a sweep of every header declaration against libGTASA's declaration DIEs.
ivf: CMenuManager's `_pad94`/`_pad9c` split into the DWARF's members (member symbols to price), `m_field2c` as
`waypoint_blip`, CAnimBlendAssociation's ABA_FLAG_* bits, and pathfind's BitfieldError. win: Pad.cpp:545's "blocked
by count", the cheat.h/FileLoader.h payments' need, and the old fragile lists in AnimManager.h and Camera.h. rwt: a
backed block-scoped form for #2547.
