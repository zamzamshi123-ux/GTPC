# 2026-11-17: CPickup::Update, a pass-1 group hook and a permuter (hd4)

**Done:** CPickup::Update (457410) goes from 281/147 to 208/136, and is byte for byte the same up to the bDoPreRender
test at 457969. It is still a draft. The only change is the plain arm's distance test, written as two nested ifs, which nothing backs. I
rebuilt pk2's group hook (the kit wasn't on this machine) and wrote a permuter that scores variants by its output.

**The hook** (scratchpad `hd4/grphook.py <worktree> <out C2.DLL>`): it runs tools/patch-c2.py's patch_vc7, then adds a
`.c2grp` section with hooks on the group path of colour_insert_region_kills (1074ea54):
- `gstart` at 1074eb8e, with each dropped range as `gdrop id= name`;
- phase 1 at 1074ed9b, for each block: `gc B<n> line= free= busy=`, then its predecessors in edge-list order with the
  group each has so far, `<-B<n>:g<k>`;
- the start of phase 2 at 1074ec16: `gg B<n> g=` for each block and `gu g= union=` for each group;
- every kill call (1074f0c6) and kill-merge call (107013af) of phase 2: `gk site=<return address> B<n>`.

The masks use C2's register numbers: 1 eax, 2 ecx, 3 edx, 4 ebx, 6 ebp, 7 esi, 8 edi. `grp.py <log>` prints the table,
and `cc.py <src> <dir>` compiles at the build's flags with the hooked copy (CLBIN=BIN2 for the version with predecessors),
with a wine prefix of its own. On the base draft its object scores the same 281/147 as the build's.

**Learned:**
- In pass 1, ebx is busy only in the plain arm's x87 distance blocks (B127-B142). It goes to $T52890 (prio -2) at the
  drop of 19 ranges. Group 1 (union: everything but ebx) covers the rest of the function, and group 5 (the x87 blocks)
  leaves ebp free.
- So a block can leave group 1 in only two ways: ebx is busy in it (the 370 constant, at prio -890 in pass 1, can't be
  coloured before the drop), or its FIRST grouped predecessor is in another group. In the base, the bDoPreRender join
  B143 has the z-test failure edge (B116, group 1) first and the xy-test failure edge (B141, group 5) second, so B143 and
  the whole weapon part stay in group 1. The symptom 2026-11-17-1249 now says this.
  (Note, hd6: 370 is range 13, in constant bucket 50, at prio -113. Range 21 at -890 is the constant 4. 370 isn't in the
  first drop at all, because pass 1 ends before it gets to 370. See 2026-11-17-2040-hd6.)
- Nesting the distance test reorders that list. B143 then takes group 5, and the group-1 predecessors get kills at their
  ends. In pass 2 `this` takes ebx in the first part, as in the original (prio 168).
- The rest is pass 2. `this`'s piece from the join on (117, free: ebx ebp) gets ebp, and pPlayerPed's weapon-part piece
  (105, free: ebx only) gets ebx. The original has tv2048 rebuilt in edi at the join, 370 in ebx and pPlayerPed reloaded.
- libGTASA can't back the nested form: its code for this test was merged with the bribe arm's, and only 1284:11 keeps a row.
  It does rule out `if (bPickedUp && pObject->m_nObjectFlags...)`, because 1298:9 starts at pObject. With the 370 test
  model first, that form gives 215/134, through an edge block into the 370 test.

**Permuter** (scratchpad `hd4/permute.py`, `permute2.py`, `permute3.py`; logs in `hd4/runs/*.tsv`, one row per variant:
its signature, then (kills in the window, window blocks not in group 1, groups, dropped ranges, the join's group), then plain and
masked counts). It ran 6 compiles at a time, about 37 variants a minute, for about 1,760 variants in all:
- r1 (702 variants), the weapon block: the 370 test (nested, model first, else-if, `bPickedUp &&`); the bDoPreRender
  test under `bPickedUp &&`; the Type chain (merged into `bPickedUp &&`, negated, switch, empty-then if/else, reversed or
  shuffled order); pObject and pPlayerPed locals; scopes; bPickedUp declared at the top. Best: 215/134 (above) or
  319/131 (a switch);
- r2 (240), the first part: the plain arm (one `&&`, nested, split, nested and split), the bribe arm's test split or its
  arms swapped, the camera arm empty, crossed with the 370 sites. Only the split forms move the join, all to 208/136;
- r3 (763): r1's sites on top of the split. Nothing below 208/136.

**Decided:** keep the nested distance test in the draft, as it shows where the pass-1 requirement is met and gets the
first part right. It's commented as unbacked. If 457410 ever matches through it, it needs a FAKEMATCH tag unless something
backs it.

**Next:** pass 2's race at the join. Find what makes tv2048's piece at the bDoPreRender test outrank `this`'s 117, and
what keeps pPlayerPed's weapon-part piece (105) out of ebx so that 370 can have it. A per-block priority hook (pk2's
contrib.py, also not on this machine) would show which reads make up the 117 and the 105.
