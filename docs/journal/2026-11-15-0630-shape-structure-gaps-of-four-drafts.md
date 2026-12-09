# 2026-11-15: the structure gaps #2583's sweep found, read in block terms (shape)

**Done:** no code changes; notes on three of the four. #2583's loop-shape sweep had flagged 455000 and 45d760 (arms
laid out late), 5664a0 (extra list walks) and 457410 (a loop through 457bde). 455000 was skipped (claimed and
released by idadse 4.4 hours earlier).

- 457410 `CPickup::Update`: no loop. 457bde is the `if (bPickedUp)` test after the weapon block; the backward `jne`
  comes from the empty-slot arm, which the layout pass's `pull` of the join leaves after the bribe test's `jmp`.
  Ours can't pull because the arm's jump to the join goes through a register edge block (`mov ebx, [esp+14h]`,
  L52911 right before the join at `order regs`) that falls into it. So the gap is the allocation gap the draft's
  notes already describe. Android's arm order (`== WEAPONTYPE_UNARMED || ...` as the then-arm) gives the same order
  and 3823 bytes against 3805. docs/symptoms/2026-11-15-0630-*.
- 5664a0 `CWorld::TestForBuildingsOnTopOfEachOther()` matches. Its extra walks in the sweep came from the draft of
  563950 inlined at both calls in NONMATCHING builds (early 43, weighted 53 < inlT 74). The original calls 563950, so
  its source gave weighted >= 74 there, about 20 more than the draft: a test for any 563950 candidate (which wasn't
  touched, being claimed within 6 hours).
- 45d760 `CReplay::ProcessLookAroundCam`: at `order regs` the 15.0 arm is in reverse postorder right before the
  join and falls into it. The original's layout is the pull of that join after the 3.0 arm's `jmp`, so there the
  15.0 arm didn't fall into the join. Static helpers (not inlined, 942), tests on a copy (929), two ifs (606 to 958)
  and a flag (the draft's code again) don't do it. PC-only, so no rows or DWARF.

**Learned:** a backward jump into a join is the layout pass's `pull`, and a register edge block falling into the
join is enough to stop it. A helper the original calls but that a draft's build inlines puts a lower bound on the
original's inliner cost.

**Next:** 45d760: what keeps a target arm from falling into its join at `order regs` (succ.py's 6 of 4463 jccs with
the fall-through first), or the exact pull/move conditions in `10761e35`. 457410: the `this` register.

Tools: build/shape/vr.py (serial variant runner), build/shape/v457.py; the layout kit's lc.sh and dump.py.
