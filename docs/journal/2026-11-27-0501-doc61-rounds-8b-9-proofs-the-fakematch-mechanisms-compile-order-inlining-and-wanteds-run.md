# 2026-11-27: doc61, rounds 8b and 9: proofs, the FAKEMATCH tags' mechanisms, compile-order inlining and Wanted's run

**Done.** Docs for the passes of rounds 8b and 9 after doc60
([its entry](2026-11-27-0140-doc60-round-8-colouring-by-name-vc6-address-temporaries-c2-pool-corrections-class-ks-limits-held-functions-and-a-merge-isnt-a-ruling.md)).
There are nine symptom files and this entry, and four earlier files got update notes. Round 8b (from 01:46Z) took
round 8's new models to the open tags. Round 9 (from 03:23Z) went after the compiler passes behind the tags that were
left. None of the passes here opened a PR: each ended in a proof that its tag stays under the current models, with
the measurements posted on the issue. aud94 (#4218) and aud95 (#4219), pending at doc60's entry, both passed.

| pass | round | issues | outcome |
|-|-|-|-|
| v6s | 8b | #3024, #3039 | cs2's statement-position rule reaches neither: #3024's x87 home and #3039's colouring take no number |
| rgx | 8b | #2892, sweep | #2892 is the only open cl 13 colouring tag, and it stays. New copy-propagation model for a loop's entry test. The sweep's classification is on #3403 |
| pal | 8b | the eight C2 numbering tags | the array-pointer lever reaches none (it only removes early temporaries). Memory-operand rank model. #2739 to 4 bytes without the probe |
| w7 | 8b | #3750 | Wanted isn't a counterexample: libGTASA's order gives its run, and the original's CPool templates are in streaming's unit-end batch. Replay's five and the RunTimedAnim children: nothing to change |
| wnt | 8b | #3750 | IsClosestCop and ComputePursuitCopToDisplace fit a held GetPosition (an unbacked include). ClearWantedLevelAndGoOnParole has no possible hold. A fitted order gives 20, left to the maintainer |
| rdt | 8b | #2739 | libGTASA's own text needs no probe for three of the four sites (11 bytes). Product rank = higher + 2 x lower + 48 |
| rd2 | 8b | #2739 | the x members are numbered at operator-= and operator-. A c2sim replay shows the two-site constraint, and no backed form pays it |
| x87 | 9 | #3024 | VC6's x87 home is decided by the optimiser's final liveness pass. Struct members are tracked by a byte of their own |
| dxt | 9 | #3039 | VC6's block weight, and the three byte-neutral change kinds. Raster gets to 148 of the 161 it needs |
| dwl | 9 | #2104, #2721, #2748, #2781, #2881, #2970 | the DWARF-locals lever is ruled out on all six. #2721's dead-colpoint lead comes to 13 bytes |
| rtx | 9 | #4199 | cl 13's inline-or-call depends on compile order. The original compiled both wrappers before RequestModel |
| ino | 9 | #2303, #2672, #2820 | compile order decides none of the three verdicts. Cost-0 inlining only happens inside a call cycle |

Still running or not yet written up, left for the next pass: k16 (#4221, merged: #4216's stand-ins from libGTASA's
DWARF locals, five `if (0)`s gone, tags kept), dat (#2746), tgc (#4222, merged: the tag comments state the current mechanisms, comment-only), rd3 (#2739's inline bodies
and controls block), aud96 (#4221's audit) and sum6.

**The 20 open FAKEMATCH issues by mechanism** (rgx's classification, with each one's newest proof):

| mechanism | compiler | issues | newest proof |
|-|-|-|-|
| C2 numbering: a count | cl 13 | #2104 (+11..+17 c1 and +1 c0), #2740 site 1 (+721 or +722 late temporaries), #2781 (+5 early pools, or +123..+170 late ahead of case 1's test), #2881 (one more early pool), #2970 (one more early temporary) | pal, dwl |
| C2 numbering: raise-only | cl 13 | #2721 (the y and z split members past the rank wrap) | pal, dwl (13-byte dead lead) |
| C2 numbering: first-reference order | cl 13 | #2739, #2748 | pal, rdt, rd2, dwl |
| inliner frequency | cl 13 | #2303 (cooling local to the comparison), #2672 (do-while(0)), #2820 (one more halving) | ino |
| cross-jumping | cl 13 | #2686 | not re-measured |
| colouring after copy propagation | cl 13 | #2892 | rgx |
| compile order of a cycle's inline | cl 13 | #4199 | rtx |
| emission order (class K) | cl 13 | #4216 | aud90; k16's #4221 |
| data order | cl 13 / LINK | #4010 | not re-measured |
| x87 home (final liveness) | VC6 | #3024 | v6s, x87 |
| colouring (block weight) | VC6 | #3039 | v6s, dxt |
| invented helper or test shape | VC6 | #2462, #2864 | pfv (round 8) |

**Counts** (`link7.py --compare`): #3750 at **21** of 11736 out of place, in 14 of 473 objects, on 41226c256, on
648156ce9 (after #4221) and on 21d81fc0a (after #4222, comment-only), as at doc60's entry. `.rdata` objects 311 of 333 and `.rdata` bytes in place 89.57% on both.
LINK 7's `.text` bytes in place were 89.82% on 41226c256 and are **19.75%** from 648156ce9 on: LINK's map now has a 16-byte
out-of-line copy of `CDebug::DebugLine3D` (#4221's empty inline in Debug.h) in pathfind.obj at 44d0a0, ahead of
CPathFind::Init, so Init goes from +0x20 to +0x30 against the original and every later function moves 0x10 further.
Objects at the original's address in LINK's code section go from 716 to 431 of 883, and the SecuROM pass's functions
off their address from 74 to 120 of 204. The object count and build.py don't see it, as the measure is cumulative
([11-26-1438](../symptoms/2026-11-26-1438-link7s-bytes-in-place-are-cumulative-so-two-wrong-sizes-can-cancel-and-the-object-count-is-the-honest-measure.md)).
build.py `matches` on each, before and after the docs. There are 28 open issues (gh, 05:06Z), as at doc60's entry: 20 of
them FAKEMATCH issues.

**Learned.** One file per finding in docs/symptoms, all from 2026-11-27-0447:

- [*VC6's x87 home and the final liveness pass*](../symptoms/2026-11-27-0447-vc6-decides-whether-a-float-stays-on-the-x87-stack-from-the-last-use-flags-of-the-optimisers-final-liveness-pass-and-tracks-struct-members-by-a-byte-of-their-own.md)
  (x87): the last-use flags, and the per-member liveness byte outside the block sets.
- [*VC6's block weight and the three byte-neutral changes*](../symptoms/2026-11-27-0447-vc6-weighs-a-block-by-its-loop-depth-times-the-ranges-it-references-and-once-the-blocks-code-is-fixed-only-three-kinds-of-change-keep-the-bytes.md)
  (dxt).
- [*Where cs2's lever applies*](../symptoms/2026-11-27-0447-vc6s-statement-position-lever-reaches-only-a-commutative-operand-order-decided-by-temporary-numbers-mod-4-so-check-the-log-before-sweeping.md)
  (v6s), with the quick test.
- [*cl 13's memory-operand and product ranks, and the pointer-local lever's limits*](../symptoms/2026-11-27-0447-cl-13-ranks-a-memory-operand-by-its-symbols-rank-shifted-left-8-and-a-product-by-the-higher-plus-twice-the-lower-plus-48-and-pointer-locals-only-take-early-temporaries-away.md)
  (pal, rdt).
- [*A loop's entry test on a copy's source*](../symptoms/2026-11-27-0447-cl-13-rewrites-a-loops-entry-test-onto-a-copys-source-only-when-the-source-is-a-parameter-an-inlined-helpers-parameter-or-a-global-copy-used-again-outside-its-block.md)
  (rgx), refining rgc's colouring file, which has an update note.
- [*CRope::Update's numbering*](../symptoms/2026-11-27-0447-crope-updates-x-members-are-numbered-by-the-inliner-at-operator-minus-equals-and-operator-minus-and-a-c2sim-replay-shows-no-backed-form-pays-both-of-its-sites.md)
  (rdt, rd2), with the c2sim replay as a tool and the two-site constraint.
- [*Wanted's emission run*](../symptoms/2026-11-27-0447-libgtasas-definition-order-gives-wanteds-whole-emission-run-pass-by-pass-the-originals-cpool-templates-are-in-streamings-unit-end-batch-and-one-function-stays-unexplained.md)
  (w7, wnt). doc60's held-function file has an update note: WorkOutPolicePresence isn't a counterexample.
- [*DWARF locals as a check*](../symptoms/2026-11-27-0447-comparing-a-functions-locals-with-libgtasas-dwarf-checks-a-numbering-pad-and-pad-names-are-member-names-while-const-0-loop-counters-are-clang-5-artefacts.md)
  (dwl).
- [*Compile order and the inliner*](../symptoms/2026-11-27-0447-cl-13-scores-an-already-compiled-callee-on-its-cost-and-always-inlines-one-not-yet-compiled-so-in-a-call-cycle-compile-order-decides-requesttxds-call.md)
  (rtx, ino). The two earlier RequestTxd files (11-26-1812, 11-25-1543) have update notes: hdr's "recursion check" is
  this mechanism.

**Decided.** No tag was added or removed by these passes or by this entry. wnt's fitted Wanted order (link7 21 to 20)
isn't landed: the order isn't libGTASA's and its include has no backing.

**Next.**
- **DebugLine3D's copy in LINK 7's .text** (for aud96 and #4221's author): find where the original has its empty
  function's copy, if anywhere, or keep the body out of pathfind.obj's run, so that `.text` bytes in place go back to
  89.82%.
- **#4216's K question** for the maintainer, as doc60 put it: does class K cover dead code whose PC proof is the
  emission order, where libGTASA's DWARF keeps the compiled-out block's locals? k16's #4221 gave the stand-ins
  libGTASA's DWARF content and kept the tags; aud96's audit of it is pending.
- **#4199**: a maintainer option. Main's .cpp inline gives the original's bytes, and rtx's rule says why (the
  original compiled both wrappers before RequestModel, as own text). Accepting the form would close #4199.
- **#2739's PC header-inline route** (rd2): 3 to 14 more never-freed c0 before WS.x is numbered, with no c1 change.
  Places the text can't show: the PC controls block, or the body of an inline called before that point that differs
  on PC (a header change, gated by cwprobe --full and link7). rd3 is on it.
- **#3039's levers** (dxt): the unlock in both read-path arms (+8, same bytes) and `numBlocks = 1` ahead of the width
  test (+12, 2 lines off) give 148 of the 161 needed. A third byte-neutral reference in b176, or one fewer range in
  b177/b178, is what's missing.
- **#2721's dead-colpoint lead** (dwl): ProcessSphereTriangle's colpoint work left in, dead, comes within 13 bytes.
  About 6 more early temporaries would open the 17th pool, but it stays dead code, so it is only worth landing if it
  ends up readable with no tag.
- **Wanted** (wnt): what holds ClearWantedLevelAndGoOnParole one pass in libGTASA's order, or the maintainer's view
  on the fitted order.
