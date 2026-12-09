# Contributing with agents

This page is the short path for a contributor working with Claude Code or another agent, one chunk at a time, with a person
reviewing. The rules are in [CONTRIBUTING.md](../CONTRIBUTING.md) and [workflow.md](workflow.md), and how to make a function
match is in [decompiling.md](decompiling.md). This page only puts them in order.

## 1. Set up

1. Enter the shell with `direnv allow` or `devenv shell`, as in the README's [Getting started](../README.md#getting-started)
   (or the tools it lists for Linux without Nix, or Windows).
2. Get the toolchain into `deps/` one of the README's three ways: the prepared zip, `tools/fetch-deps.py` and
   `tools/extract-deps.sh`, or your own copies. The build doesn't need the game, but playing a build does, and your copy
   never goes in the repository.
3. `python3 tools/build.py` must end in `matches`.
4. Have `../gtasa-android` next to this repository if you can, as it's where names and a starting point come from. It and
   its migrated IDA database are the only things that may be copied from. Tell your agent so, and make sure it passes that
   on to any helper it starts: **no other GTA decompilation or reimplementation, in any form.**

## 2. Pick something and claim it

Comment on the issue before starting ([claims](workflow.md#claims)). Good first tasks, smallest first:

- **A FAKEMATCH cleanup** (label `cleanup`): a function that matches only through a workaround. The job is to find the
  natural form, and the build has to keep matching. They come in families, so one finding often closes several.
  `gh issue list --label cleanup --state open`
- **A draft in `src/`**: a function under `#ifdef NONMATCHING` that works but doesn't match, with a comment saying what
  differs. The `#ifdef` goes when it matches.
  `grep -r nonmatching config/matched` lists them.
- **An unclaimed chunk**: an open `decomp-chunk` issue with no claim in its comments. Small files are the best start, and
  the issue lists each function's size. Those labelled `renderware` are C, built with VC6 at `/O2 /G5 /Ob2`.

## 3. Run the agent

- Ask it to work on the issue: the [`match-chunk` skill](../.claude/skills/match-chunk/SKILL.md) takes it from there (claim,
  translate, compare, FAKEMATCH, drafts, pull request). Point it at the issue number.
- **One agent per checkout**, as agents build in the tree and two would overwrite each other's `build/`.
- **Several agents in parallel** get a `git worktree` each, with `deps/` symlinked in. The worktrees share the main
  checkout's `.git`, so:
  - create branches with `git switch --no-track -c ...` and push with `git push origin HEAD:refs/heads/<branch>`, as tracking
    writes the shared `.git/config`, and with several agents at it `could not lock config file` comes up often;
  - a sandboxed git command can leave an empty `.git/config.lock` behind that blocks every worktree. Only remove it once
    you're sure no Git process owns it;
  - don't use `git stash`, as it's shared, and tell each agent its worktree's path, so that none switches branches in
    another's checkout.
- **Mind your machine.** `ML.EXE` starts one process per file at once, so don't raise `BATCH` and `JOBS` in
  `tools/vc7.py` to speed things up.
- **Wine needs Unix sockets**, which Claude Code's Bash sandbox blocks: let the agent run builds outside it.
- **When a function won't inline the same way,** point the agent at [the logging compiler](decompiling.md#the-logging-compiler),
  which shows the inliner's decision and scores.
- **Keep the claim alive.** A claim expires after 6 hours with no activity, so an agent that takes longer has to comment on
  the issue from time to time saying where it is ([claims](workflow.md#claims)). Tell it so if it's working unattended.
- **Keep the tree building as it goes**, and leave room to wrap up: the checks, the symptom files, the journal entry and
  telling the issue where things stand. A big file usually takes several sessions, so merge what each one delivers.
- **Release what you stop.** When you won't continue a chunk now, say so on the issue with what's left
  ([claims](workflow.md#claims)).
- **Check what it reports.**
  - Agents under-report workarounds. Pointer arithmetic, `__asm` and the like must carry `// FAKEMATCH (#N): <why>` with a
    `cleanup` issue, so look through the diff for them.
  - A byte match can't see everything. Read the listing of where each reference went, as a placeholder label has no name to
    be checked against.
  - Moved code can break with no fault at all, so judge a draft by playing it and looking at the frames, not by the log
    (`tools/playtest.py`).
  - A failed compile is reported as a failure: never let one pass for a result.
  - Scratch files stay out of the repository.

## 4. Verify and open the pull request

- Run the [checks](workflow.md#before-a-pull-request), and read each result: nothing runs on the pull request, so they're what
  it's trusted on.
- Commit and push on the branch. New commits, no amend and no force-push.
- The title starts with the issue number (`#142: ...`), and the body says which functions matched, which were left and why,
  which `cleanup` issues it opened and that the checks passed. `Refs #N` while functions remain and `Closes #N` when the
  chunk is done. GitHub closes an issue for a "close #N" in any sentence, even one saying the opposite, so don't write one.
- The maintainer squash-merges it and resolves any conflicts with `main` ([how](workflow.md#landing-pull-requests)).
  Open it as a draft if it isn't finished. Once it's open, stop watching it and move on: don't spend an agent keeping it
  up to date. The maintainer only comments if they need something from you.
