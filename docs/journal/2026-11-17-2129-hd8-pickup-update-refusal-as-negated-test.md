# 2026-11-17: CPickup::Update, the refusal chain as a negated test (hd8)

**Done:** CPickup::Update (457410) goes from 208/136 to 2/0, and is still a draft. The two instructions left are the
order of an `fst`/`fstp` pair into two stack slots in the regeneration branch (45876f). Every register and every
other instruction now agrees. Changes:
- the refusal chain is `if (!(...))` wrapping the shake test, WeaponForModel and the switch, in place of
  `bPickedUp = false;` and a third `if (bPickedUp)`. libGTASA's rows back it: 1437-1443, 1437:11, then 1445 (the
  shake test), with no row for 1444;
- three statement orders are read from the original's bytes: ReturnValue's store between Remove() and
  ReportFrontendAudioEvent in the floating package's arm, before Remove() in the 2P arm, and `MonetaryValue != 0`
  first in the once-only case's GiveDelayedWeapon test.

**The hook** (scratchpad `hd8/piecehook.py <worktree> <out C2.DLL>`, hd4's group hook plus two more): COLOUR_START
saves the function, and before each `node` line an `nb id=<n> B..` line lists the blocks whose live set (+50h)
has that range. Each `gdrop` line gets the dropped range's blocks too. `pieces.py <out dir> [names]` prints each
pass's pieces of the named ranges, compacted. `pbatch.py <probes.py>` (with `BASE=<file>`) runs probes and prints the
counts, the 370 facts, the shake test's group and which pieces of `this` and pPlayerPed hold the shake test and the switch.

**Learned:**
- hd6's question, answered: in the base, `this`'s pieces after the first group path are 1-20+371-376, 143-163,
  171-188 and 197-280. pPlayerPed's weapon-part piece is 198-261. So the cut before the refusal chain does come from
  the first path: a kill at the start of the edge block where the Type chain's failures meet (group 6 enters it too),
  and pieces that start at their first use. No group boundary at B216 can come from the first path in that form, as
  hd6 found.
- The way out was elsewhere. The threaded `bPickedUp = false` edges of the refusal chain met every other cleared-flag
  edge in one edge block before the State test, and its first predecessor was the chain's last test (group 5). The
  State test and the end then joined group 5. Without the store, that block's first predecessor is in group 1, and
  the whole second colour pass changes (symptom 2026-11-17-2129). The wrong-program probes showed the way: seven
  separate ifs (74/42) and `return` in place of the store (67/39).
- With the new form, Android's single `&&` for the plain arm's distance test is still worse (281/155), so hd4's nested
  form stays. It's unbacked and needs a FAKEMATCH tag if 457410 is ever accepted through it.
- Android's ReturnValue orders in the on-street, once-only, money and for-sale cases each make it 3/1 (6/4 all four
  together). The original's bytes agree with the draft's orders there.

**Tried for the last pair, without effect:** DistanceSqr declared at its use, after TempZ or on its own line,
`this->GetCoorsX()`, the falling pickup's `GetTimeStep() * 0.01f`, the DWARF's `ModelIndex` declared without a use.
Worse: the y term first (10/1), `GetCoors().x` (175/62), the x term as its own statement (85/23), ModelIndex used
(19/10). The commute log has the x factors ordered by C2's symbol-number hashes (tv1412/tv1419, $T53100/$T53104), so
the order may follow a temporary's number somewhere else in the function.

**Next:** find what flips the two x factors' order (the second `commute ... line 1914 mul` line), which decides
which GetCoorsX temporary is stored first. The temporaries' numbers come from how many temporaries the IL makes
before this point, so look for a code-neutral form earlier in the function. If 457410 then matches, it needs a FAKEMATCH tag for
the nested distance test.
