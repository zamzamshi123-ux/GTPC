# Two PRs that each pass can break a count window together, so predict the pair from one PR's shift and the other's map

Family: tools

**Symptom:** two open PRs each build `matches` on their own base, with every count-fragile function at shift 0, but
`main` with both differs in one fragile function. hdm's #4289 (three header bodies to their `.cpp`, each -2 in its
readers) passed on 9f638205e. The maintainer's #4288 (aeh: the audio headers out of the precompiled header, paid by
Pool.h's DWARF layout) passed on its own base too. #4288 landed first (cab4ae61a). After that, #4289 on `main` gave
PedGroup.cpp's 5f8180 (`CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTask`) 9 bytes off, and the merge loop
set #4289 aside. aud119 reproduced it (#3750 [7229829803](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7229829803)):

```text
build/gta_sa.exe doesn't match config/gta_sa_patched.sha256, sha256 813398c2b5d1a33bac165597793c58b64395fd7e8973df75decf7cb05577935c
9 bytes differ, the first at file offsets ['0x1f7867', '0x1f7869', '0x1f786a', ...]
  5f8180 ZNK33CPedGroupDefaultTaskAllocatorChat20AllocateDefaultTask: 9 bytes
```

Both PRs moved PedGroup's window. #4288 took PedGroup from -4..+1 to -0..+5, so it had no room downward left. Only one
of #4289's moves reached PedGroup.cpp, CPedStuckChecker's constructor, and it took -2.

This is [11-21-0120](2026-11-21-0120-two-data-placements-that-each-fit-a-count-window-can-overflow-it-together-so-measure-them-combined.md)'s
case (two data PRs and Stats' 55a780), here between a code-order PR and a precompiled-header one, and across the two
fleets. [docs/workflow.md](../workflow.md#before-a-pull-request) already says to check `main` after a burst of merges.

**Try:** predict the pair from the PRs' cwprobe maps, then build it.

- **aud119's `predict.py`** (zsrv's scratch `fm/aud119/kit/predict.py MAIN.json PR.json OTHER.json`) reads three
  `cwprobe --full` JSONs: the base, one PR on that base, and the other PR. For each unit it finds the PR's single shift
  d (the one for which the PR's 64-shift map is the base's moved by d), then moves the other PR's map by d. Run on
  aud119's `g/main`, `g/pr` (#4289) and `g/a4288` (#4288):

  ```text
  Camera.cpp                   main    -12..+0 pr     -8..+4 d=-4 other     -8..+4 -> predicted -4..+8
  ControllerConfig.cpp         main     -6..+6 pr     -4..+8 d=-2 other    -2..+10 -> predicted -0..+12
  PedGroup.cpp                 main     -4..+1 pr     -2..+3 d=-2 other     -0..+5 -> predicted DIFFERS at 0
  train.cpp                    main    -2..+32 pr    -32..+0 d=-4 other    -32..+0 -> predicted -32..+4
  ```

  (four of its 21 lines, each line's 64-shift map left off; PedGroup's starts `..######`, failing at 0 and +1).
  It named PedGroup alone, and the real build of the two agreed. A unit whose map has no single d (carai, carctrl)
  isn't predicted, so build the pair if one of those is close to an edge.
- **Fix the PR that lands second, by its one move.** aud119's #4290 was hdm's commit, a merge of `main` cab4ae61a (never
  rebased) and one commit that kept CPedStuckChecker's constructor in PedIntelligence.h. Its comment was corrected too:
  the original has an out-of-line copy at 5ff980. Gates on #4290: `matches` twice,
  `count-windows.py --shifts -2:2` 19 of 19 at 0, own 18 =, seq3 438 → 436, `.text` in place 94.97% → 95.19%.
  ControllerConfig came out at -0..+12, with no downward room left, as predicted. #4290 landed as 2a6de150b, and
  #4289 was closed.
- **Check the whole queue at once** (cmb, 2026-11-27 23:40Z; zsrv's scratch `fm/cmb/kit/run.sh`, `all.sh`).
  1. Merge every open PR, both fleets', into a worktree at `main`, in landing order (`git merge --no-gpg-sign`).
  2. Compare the merged tree (`git rev-parse HEAD^{tree}`) with `main`'s as it lands. cmb's f8eceb298 plus #4292's
     head gave exactly the tree of 5dbcad871 (e0815094), the squash of #4292, so nothing was left to combine.
  3. Build, then run `cwprobe --full`, `link7.py --compare` on the real and emulated orders, and seq3. With `full`,
     also run `try-func --all`, `check-relocation`, `--nonmatching` and a second build.

  A queue that matches at its tip, with every fragile function at 0, is the tree the merge loop will check. One that
  fails names the pair to fix before the loop finds it, and `predict.py` over the PRs' JSONs says which pair.
