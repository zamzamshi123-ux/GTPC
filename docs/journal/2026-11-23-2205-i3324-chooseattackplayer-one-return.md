# 2026-11-23: i3324, CTaskSimpleFight::ChooseAttackPlayer returns once

**Job:** apply fmo3's form for #3818's ChooseAttackPlayer (624710) tag, posted on #3818, and re-measure.

- *The form.* libGTASA's epilogue is on 1647:2, the one-tab `return nChosenMove;` at the end, which under r15c means a
  single return statement (fmo2's rule: two or more put the epilogue on the `}`). The ground-target arm, where
  Android's text returns early, now clears `bLookForTarget` instead, so the heading search is skipped the same way and
  the function reaches its one return. The store's branch is Android's plain `if (fBestHeading > -10.0f)
  pPed->m_fDesiredHeading = fBestHeading;`.
- *DWARF.* bLookForTarget stays libGTASA's `const 1`: the store's dbg.value is dropped with the folded block, as with
  the `if (m_pTargetEntity) bLookForTarget = false;` Android's comment explains (fmo3's r15c check).
- *cl 13.* `try-func.py src/Game/Task/TaskAttack.cpp`: 0 failed, every function of the file, count-fragile ones
  included. i3818 had read the tag as needing a block that ends in a return; with the early return gone from the
  ground arm, cl gives the store's block its own epilogue copy anyway, so what forced the tag's two returns was the
  ground arm's return, not the store's.
- Tag removed. Gates on the final tree: all seven, gen-ide `--check` and check-build-tools pass.
