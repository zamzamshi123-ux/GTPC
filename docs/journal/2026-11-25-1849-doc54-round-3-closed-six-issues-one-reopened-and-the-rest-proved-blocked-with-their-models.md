# 2026-11-25: doc54, round 3 closed: six issues, one reopened, and the rest proved blocked with their models

**Done (this pass).** The last round-3 results as symptom files, and the round's record below. Four new files and
updates to six:

- **unr2 (#4148) and aud62 (#4150):** the loops file
  ([11-25-1722](../symptoms/2026-11-25-1722-a-float-loop-with-as-many-indirect-loads-as-stores-stays-rolled-so-a-bound-read-through-the-pointer-can-replace-an-indexed-constant-store.md)),
  which doc53 wrote from unr2's result before its PR, now describes the landed form and cites main's lines. cl 13's
  unroller has two independent gates, the invariant-store veto and the count gate (indirect loads equal to indirect
  stores). The switch's `pSkidmark->Type` is libGTASA's form, and aud62 reproduced both gates with its own compiles.
  aud62's column rule is a new file
  ([11-25-1842](../symptoms/2026-11-25-1842-clang-puts-a-member-reads-row-at-the-member-names-column-for-an-array-element-as-for-a-pointer-so-the-operands-length-not-a-bracket-tells-the-spellings-apart.md)):
  clang puts a member read at the member name's column for `a[i].m` as for `p->m`, never at the `[`. Pin `if(`
  against `if (` from the condition-start column first. The 11-24-1647 live-store file says the store is gone.
- **cs2 (#4149) and aud63 (#4151):** a new file on the backed +2 precompiled-header payment
  ([11-25-1845](../symptoms/2026-11-25-1845-a-backed-precompiled-header-payment-is-a-home-move-into-it-of-something-pc-has-paid-down-with-declarations-nothing-defines.md)).
  It is a home move of CLightFxs into specialfx.h (+13), paid down by five declarations nothing defines (-11). The file
  says why only a home move can be an addition PC has, and that docs/decompiling.md's negative payments (rmd) allow the
  removals. The stand-in file (11-25-1543) has the landed CShadows fix, aud63's confirmation from the exe's four calls,
  libGTASA's `...Eb` exports and Android's `true`/`false` calls, and the `--accept` check: it rewrites the renamed
  matched rows exactly but adds five bogus library alias rows, which have to be reverted. The left-out file (11-25-1706)
  links the negative payment. The rooms file (11-24-1647) has the rooms after #4149.
- **pchx** (research, #3750 comment 7170774523): two new files. No way of making or using the precompiled header frees
  the 17 units without freeing the original's holds elsewhere, because both lie on one axis
  ([11-25-1846 (one axis)](../symptoms/2026-11-25-1846-no-way-of-making-or-using-the-precompiled-header-frees-the-seventeen-units-without-freeing-the-originals-holds-elsewhere-as-both-lie-on-one-axis.md)).
  A header's `.bss` effect needs its inline bodies in the `.pch`
  ([11-25-1846 (bodies)](../symptoms/2026-11-25-1846-a-headers-bss-effect-needs-its-inline-bodies-in-the-pch-so-a-precompiled-class-whose-bodies-each-unit-parses-breaks-the-bss-as-if-the-header-were-out.md)).
  The seventeen-units file (11-25-0139) links both.

**Round 3's record.** Round 3 (2026-11-25) put a measured compiler model behind each open FAKEMATCH issue it took:
logging compiles of minimal functions, C2's pool, scheduler, inliner and unroller hooks, then the real function. Each
agent either removed tags with the same bytes or showed that no readable form gives what the compiler needs. sum3 posted
the round's status on #3296 while l61, wid, unr2 and cs2 were still running
([comment 7167798617](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7167798617)), and a
correction to its first decision
([comment 7169495659](https://github.com/Almamu/gtasa-pc-matching/issues/3296#issuecomment-7169495659)). With those
four landed, the repository's open issues went from 47 at the round's start to 41, 34 of them FAKEMATCH issues.

Closed (6):

| issue | function | PR (audit) | the model that closed it |
|---|---|---|---|
| #2547 | d3d9 DXT1 / ImageFindFormat helpers (VC6) | #4126 vch (aud58) | VC6's inliner offers a static referred to once at any size, so plain statics give the copy-numbered labels |
| #2302 | CAEVehicleAudioEntity::ProcessAIHeli | #4127 sch (aud59) | the scheduler cuts blocks into 82-node regions, so single bracket pairs ahead of the cut pay the count |
| #3489 | CWaterLevel::CalculateWavesForCoordinate | #4131 hdr (aud60) | a frame slot: `float &Shading = *pResultShading;` replaces the dead reads |
| #1067 | CPedStuckChecker::TestPedStuck | #4136 esc (mrl) | a dead store to an escaped local survives only if a call can follow in its scope, so it is pEntity's own assignment (a note) |
| #2732 | CSkidmarks::Render | #4148 unr2 (aud62, #4150) | the unroller's count gate: loads equal to stores keep the loop rolled with every setter through one `vert` |
| #4061 | inline bodies and declarations outside their homes | #4131 hdr (15 to 4), #4143 l61 (4 to 1), #4149 cs2 (aud61, aud63 #4151) | a stand-in's signature read off the exe's calls, paid by home moves and declarations nothing defines |

Reopened: #2167 (_rwD3D9RenderStateOpen/Reset), by aud58's #4133. VC6's inline budget shows the shared start was out
of line, but not that it was four functions or that they returned TRUE. Partly fixed: #2781
(PlayBackThisFrameInterpolation, #4129), its triple packet read now one `uint8 Type`. The loop-head self-comparison and
the case-5 probe are proved blocked.

Proved blocked: 26 in sum3's table, 25 outright and #2668 with a lead. Each has the requirement the compiler states as
a number or an event, and the readable forms measured against it:

| model | issues | what no readable form gives |
|---|---|---|
| C2 pool replay (c2a) | #2101, #2104, #2671 | the locals and early temporaries the replay needs (#2101: Δlocals +20..+24 or -8..-18, the best honest total is +3..+5) |
| late temporaries, tvN = 32 x pools + late ones (c2b, mrl) | #2721, #2730, #2735, #2740, #2881 | the pools or the residue mod 32 (merged repeats move whole pools only, every late number alike) |
| pool race (lds) | #2970 | the probe's held early temporary wins pool 1024 from the locals, and a guarded do-while gets the numbers but not the loop |
| code-less test classes L, V and T, and shaping constructs (cfa, cfb) | #2303, #2739, #2748, #2820, #3175, #2356, #2672, #2686 | a readable construct that reaches the pass the tag steers (inliner frequency, locals numbering, layout, threading) at that place |
| scheduler regions (sch) | #2291 (VC6) | 69 paren nodes ahead of cut 2, where the SDK macros give 59 and readable single pairs at most 64 |
| VC6 inline budget (vch) | #2462 | the caller at 564..597 nodes, where it is 492 |
| VC6 aliasing and late ranks (vcv) | #2668 (lead: a forwarded `dst[3]` tree), #2715, #2762, #2799 | a rank of its own for a re-read, which only `volatile` gives; ties fixed by the SDK's parameter order |
| VC6 frames and member homes (vcv, vcf) | #3024 | cp.y's home first, where the SDK's cross product defines x first |
| cl 13 register priority (vcv, vcf) | #2726 | raster's priority under the counter's (41 to 32 against 35), which the volatile buys |
| `.rdata` copy order (hdr) | #4010 | another order of an object's `.rdata` copies: ld and LINK keep it, and an empty `/Yu` that fixes it holds 3 functions |

A mechanism and no form: #2751 (split-member first-reference order), #3258 (a precompiled inline: streaming.cpp's
`.bss` backs the placement half, the names half has no evidence), #3039 and #2864 (VC6 block layout and cross-jumping).
Not in the round: #2892 (Almamu's gtr2, #4119).

Corrections during the round, each made in the docs: #2970's probe does move `$T` numbers (lds over c2b); #2167's split
isn't evidenced (aud58 over vch); the repeat lever moves whole pools only (mrl, lds over esc); EulerToQuat's brackets
are the original's text (aud61); `try-func.py --accept` does write a renamed matched row (aud61 over doc52); Render's
switch is libGTASA's form (aud62 over unr2); and specialfx.h's DWARF lines for CLightFx and CLightFxs are libGTASA's
:405 and :426 (aud63 over cs2 and fmc). The precompiled-header question (#3750) ends with no build change: pchm2 found
the 17 units weren't a separate project, sum3's correction withdrew the per-unit setting, and pchx ruled out every
other configuration. The round's docs went in as #4134 (doc51), #4142 (doc52), #4147 (doc53) and this pass.

**Learned.** A model that states the compiler's requirement as a number makes "blocked" a proof rather than a failed
search, and it shows which lever could ever work. Audits keep the record honest: three of the round's closing results
(l61's brackets, unr2's switch, cs2's DWARF lines) had their evidence corrected after landing, each in a comment-only
PR. A count payment that must reach every unit is best made in the precompiled header, and the only additions PC has
are home moves.

**Decided.** Nothing new for the maintainer beyond sum3's decision 2: keep the proved-blocked issues open as known debt
(#4088), or close them with their model as the record.

**Next.** Rooms after #4149 are tight upward: PedGroup +1 (any precompiled-header addition of +2 breaks it), Stats +1
and carctrl +3. Camera still has one symbol downward. cs2's pool of negative payments left in the precompiled header
is `CVector::Eq` (-3), `CAESound::SetHeadroom` (-2) and `CLightFx::DrawQuad` (-30). For the 17 units, what's left is
per unit: what each had ahead of its held functions in the original, or a different C2.
