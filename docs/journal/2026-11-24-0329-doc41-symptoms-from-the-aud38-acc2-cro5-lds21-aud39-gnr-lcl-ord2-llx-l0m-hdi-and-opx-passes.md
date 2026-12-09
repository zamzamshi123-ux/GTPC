# 2026-11-24: symptoms from the aud38, acc2, cro5, lds21, aud39, gnr, lcl, ord2, llx, l0m, hdi and opx passes (doc41)

**Done:** I wrote up the rules from our aud38 #3993, acc2 #3994, cro5 #3996, lds21 #4000, aud39 #4002, gnr #4004, lcl
#4008, ord2 #4012, llx #4013 and l0m #4015, and from hdi #4018 and opx #4020, which merged while I wrote this. doc40's
#4019 had merged before I started, so the branch started from main 8a7ce301d, and origin/main f59f53209 is merged in. Almamu's own passes aren't
here. swm was written up by doc40; tgr3 opened no PR and found no new rule (below); spl's results were written up by
earlier passes.

I re-read every libGTASA row I cite with Android's `tools/lines.py --cols` (outputs in
`~/.cache/gtasa-pc/fm/doc41/lines/`), and every location list and DIE with doc38's batch `bvloc.py`. GetPedFlag's
abstract DIE (PedType.cpp:336, only `nPedType`) came from the DWARF dump itself. Every line of ours I cite is as it is
on main f59f53209. The cites doc40 wrote against dfa9bbb28 in the files I touched were re-pointed with doc40's
`repoint.py` and the moved ones checked by hand.

New files:

- [11-24-0257, mem-initializer lists](../symptoms/2026-11-24-0257-a-constructors-mem-initializer-stores-keep-the-lines-theyre-written-on-so-libgtasas-store-lines-give-the-lists-order-and-stores-above-the-brace-row-are-a-list.md)
  (order): ord2's 89 constructors.
- [11-24-0257, operand order by row pairs](../symptoms/2026-11-24-0257-pair-a-lines-rows-by-code-offset-an-inversion-is-operand-order-and-an-operator-nearer-the-start-than-the-left-operands-shortest-spelling-puts-the-operands-the-other-way-round.md)
  (order): lds21's operator-column rule, opx's exact form of it and its inversion test.
- [11-24-0257, `!f()` against `f() == 0`](../symptoms/2026-11-24-0257-clang-puts-a-not-tests-compare-at-the-calls-column-and-an-equals-zero-tests-compare-at-the-equals.md)
  (flow): aud39's FindExactWord.
- [11-24-0257, an explicit `if` round a loop](../symptoms/2026-11-24-0257-a-loops-first-test-at-an-if-condition-column-a-level-above-the-latch-and-lines-before-it-is-an-explicit-if-round-the-loop.md)
  (loops): lds21's RsDestroyPresetViews.
- [11-24-0257, DWARF locals our text lacked](../symptoms/2026-11-24-0257-a-dwarf-local-our-text-lacks-goes-at-its-dies-scope-and-androids-assigned-form-of-it-often-gives-a-range-libgtasa-lacks-where-an-unused-declaration-doesnt.md)
  (locals): lcl's 44 locals, and why Android's assigned form isn't automatically libGTASA's.
- [11-24-0257, rsw12's sweep caveats](../symptoms/2026-11-24-0257-rsw12s-sweep-classes-over-report-line-0-is-the-first-rows-line-order-flags-come-from-androids-inlined-callees-and-e-is-no-list-not-no-location.md)
  (tools): l0m's line-0 artefact, ord2's inlined-callee order flags, lcl's `e=[]`, llx's Android-text triage, opx's
  column class.
- [11-24-0257, header columns](../symptoms/2026-11-24-0257-libgtasas-headers-are-tab-indented-and-a-header-lines-columns-are-the-union-of-every-copy-so-fit-them-on-token-starts-at-one-shift-per-function.md)
  (tools): gnr's tab offsets and hdi's union and one-shift rules.

Extended:

- 11-21-0401 (DW_AT_accessibility): acc2's labels, friend costs, the decorated name's access, and what stays.
- 11-20-1525 (after a failed build): acc2 met the same trap.
- 11-19-2311 (the splice test): the splice compiles Android's inlined callees (lds21's LoadPedData), lcl's scope walk
  and llx's ReadDirFile/KillPlayer.
- 11-19-2311 (a region a tab deeper): lds21's StreamRequiredAnims column is spacing, and l0m's four block placements and
  its tag.
- 11-23-1432 (constant initialisers): cro5's sixth round, and aud38's rule that a redundant constant store is
  invisible.
- 11-23-2320 (RV notes): aud38's both-sense splices of CWeather::Update.
- 11-23-2320 (a parameter's list): aud38's rule on where a copy sits.
- 11-23-1635 (same-typed locals): llx's crossed lists, the declaration rename and the accumulator/output pair.
- 11-23-2320 (a sum before a Sqrt): llx's `x = v; x *= k;` sites.
- 11-23-1635 (statement shapes): llx's fAlpha in if/else arms.
- 11-23-2320 (merged if-chain): lds21's body-depth reading of PlayerControlZelda.
- 11-23-2320 (casts): gnr's crY2 counter and VC6's cast cost.

**Learned:**

- l0m's duplicate tag was on main until aud41's #4032, which merged while I wrote this. The coordinator's c14eb9340
  had dropped it on the branch after #4015 was squashed, so the squash ea59164c5 carried both `FAKEMATCH (#3818)`
  comments in `CConversationForPed::IsPlayerInPositionForConversation` (above the function and on the `else`). The
  wrapping-block file says what happened.
- RsDestroyPresetViews' 1046:9 only reads as `if (` at depth 1 with four-space indentation, which the `PresetViews =
  NULL;` and `NumPresetViews = 0;` stores at 1061:17 and 1062:20 confirm. With tabs the condition would be at :6.
- tgr3 re-tested all 263 FAKEMATCH lines with the newer methods and landed nothing. Its findings confirm existing
  tags (#983, #2238, #1118, #3473) or show a line-0 rule has nothing to read (#2686's switch, whose cases store phi
  constants on line-0 rows, and #2244), so no symptom file changes. Its #3547 measurement (seven TRUE-store placements,
  none giving SurfaceB's +0x22c start) is on #3547.
- hdi's #4018 and opx's #4020 merged after my first commit, together with Almamu's #4017, which reorders carctrl.cpp's
  definitions. doc40's `repoint.py` maps lines through a difflib alignment, which can't follow a moved block, so I
  re-pointed every cite by its text instead (`~/.cache/gtasa-pc/fm/doc41/kit/repoint2.py`: the cited block's unique
  exact match in the new file), and kept libGTASA's own line numbers (Events.h:999) out of it.

**Decided:**

- lds21's operator-column rule and opx's exact form and inversion test are one file, as opx refines lds21's rule.
  aud39's `!`/`== 0` rule is its own file (flow) and links to it.
- gnr's tab rule and hdi's rules are one tools file, and the cast file keeps the General.h story and links to it.
- The rsw12 artefacts from four passes are one tools file, since each is a caveat on the same sweep's classes.
- aud38's copy-placement rule went into the parameter file, which has the copy rule it limits, and its redundant-store
  rule into the constant-initialiser file, next to the HeightDiff case that shows it.

**Next:** neg's #4022 (zero tests respelled toward `!x`, extending aud39's rule), aud40's splxf gotcha and static-DIE
check, and whatever merges after #4020.
