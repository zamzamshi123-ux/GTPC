# 2026-11-06: One list per source, and merging by itself

**Done:** `config/matched.csv`, `aliases.csv` and `labels.csv` became directories with a file per source file. `verify` now
squashes a pull request into `main` when it passes, through `tools/ci-merge.py`.

**Learned:** branch protection and so `gh pr merge --auto` aren't available on this plan for a private repository. A merge
made with a workflow's token doesn't start `push` workflows, so `ci-merge.py` has to start `report` itself.

**Decided:**

- Every pull request edited the same three files, so two could conflict with nothing in common, and parallel work would
  have hit that all the time.
- Pull requests that change anything but `src/`, `asm/`, `docs/` and the three lists aren't merged by themselves, as `verify`
  runs `main`'s tools and workflows whatever a pull request does to them. Drafts aren't either.

**Next:** a chunk with virtual functions.
