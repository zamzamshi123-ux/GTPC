# Workflow

The decompilation is split into chunks, one GitHub issue each, for people and agents alike.
[decompiling.md](decompiling.md) has how to make a function match, and
[contributing-with-agents.md](contributing-with-agents.md) the short path for working with an agent.

## Chunks

Each issue is labelled `decomp-chunk`, plus `game` or `renderware`, and covers one source file, or part of one when a
file is too big for an issue. The body lists the functions with their address and size. There were 384, and libraries
have none, as they aren't decompiled. All of them are closed: `tools/issues.py`, which wrote them from
`config/functions.csv`, went in #4886.

## Taking a chunk

1. **Claim it** with a comment on its issue, so that nobody else starts it ([Claims](#claims)).
2. **Branch** from `main` (`chunk-<issue>-<short-name>`).
3. **Decompile** its functions into `src/<unit>`, the unit from the issue's title (step by step in
   [decompiling.md](decompiling.md); agents can use the `match-chunk` skill).
4. **Check** it ([Before a pull request](#before-a-pull-request)).
5. **Open a pull request** that references the issue, `Closes #N` once every function of the chunk matches and `Refs #N`
   otherwise. Start the title with the issue number (`#142: CEntity's position functions`), so that the list shows which
   issue each change belongs to. Draft pull requests are welcome for work in progress.
6. **Landing it is the maintainer's job**, conflicts included. Open pull requests are squash-merged into `main`
   ([Landing pull requests](#landing-pull-requests)), so stop at the open pull request, and open it as a draft if it isn't finished. Once it's
   open you're done: don't keep it up to date with `main` or watch it. It's closed when its commit lands, which shows its
   number, and the maintainer only comments if they need something only you can answer. Nothing runs on a pull request, so
   [the checks](#before-a-pull-request) you ran are what it's trusted on.

   A branch stacked on a squashed one has to be rebased onto `main`, as it still carries commits that are already there.

## Claims

- **A claim** is a comment on the issue ("Taking the whole chunk.", or the functions you're taking, with the branch if
  there is one). Nobody else starts those functions meanwhile. Claim one chunk at a time per person or agent.
- **It stays valid while there's activity**: a pull request (a draft counts), a push to its branch or a comment on the
  issue. If it takes longer than 6 hours, an agent has to comment on the issue from time to time, saying where it is, before
  the 6 hours are up each time.
- **After 6 hours with no activity the claim has expired**, and anyone may take the chunk with a comment saying so. Work
  already pushed is the new claimer's starting point.
- **Releasing a claim**: when you stop with work left, say on the issue what's done, what's left and what you'd try next.
  A released chunk is free at once. Don't hold a claim you aren't working on, and don't leave work unpushed: a function
  that works but doesn't match is a draft, which goes in through a pull request where the next person can pick it up.
- **Partly done chunks** stay open, having said `Refs #N`. To continue one, claim it again and start from the comments on
  the drafts in `src/`, which say what differs.
- **Cleanup issues** (label `cleanup`) are claimed the same way.

## Done

- A function is done when `tools/build.py` ends in `matches` with it: the build is the record. Whatever it places from
  `src/` counts as matching (`config/matched/` and `config/data/` listed it, and `try-func.py --accept`/`--draft`
  wrote them, until #4886). `tools/try-func.py SOURCE` compares a file's functions with the original's as you work.
- **Work in progress** stays in `src/`, in `#ifdef NONMATCHING` with a comment saying what differs, until it matches;
  only a build that defines NONMATCHING links it ([decompiling.md](decompiling.md#non-matching-builds)).
- **Bytes the crack rewrote don't stop a function**: if what differs is only the forms the crack reassembled some functions in,
  `try-func.py --equivalent` records it as equivalent in `tools/securom/securom.csv` ([decompiling.md](decompiling.md#equivalent-functions)).
  If VC10 also gives the Steam exe's bytes for it, `--dual` records it as dual ([decompiling.md](decompiling.md#dual-matches)).
  The build links both from `src/` through the SecuROM pass ([decompiling.md](decompiling.md#the-compact-and-normal-exes)).
- **Workarounds are marked**: code that matches but probably isn't what the original said gets a `// FAKEMATCH (#N): <why>`
  comment and an issue labelled `cleanup` to find the natural form ([decompiling.md](decompiling.md#workarounds)). They're
  fine to merge: the function counts as matching, and the issue keeps the debt visible. Anyone may open a `cleanup` issue
  without asking.
- **What was learned is written down**: anything new in a file of [symptoms/](symptoms/README.md), and an entry in
  [journal/](journal/README.md).

## Before a pull request

```sh
python3 tools/build.py                 # must end in "matches"
python3 tools/try-func.py --all        # everything the link places still compares clean
python3 tools/build.py --nonmatching --link-only   # the non-matching build links
python3 tools/check-relocation.py      # the game still moves
python3 tools/report.py --summary
python3 tools/gen-ide.py --check       # if you added, removed or renamed a file (in ide/vs2025's projects): run it without --check
python3 tools/check-build-tools.py     # if you changed tools/
python3 tools/securom.py --check-tool  # the build's C SecuROM pass (tools/securom/securom.c) is securom.py's byte for byte
python3 tools/count-windows.py --shifts -2:2 --check tools/count-windows.csv   # no count window got narrower
```

`verify.yml` runs all of these on a pull request, as its one check, `gates` ([Pipelines](#pipelines)).

What each says:

- `build.py` makes two exes of one link, LINK 7.0's (`build/link7/gta_sa.exe`)
  ([the compact and normal exes](decompiling.md#the-compact-and-normal-exes)). **Compact**, `build/gta_sa.exe` (and
  the same file as `build/gta_sa_original.exe`, which the tools read), is that link after the post-build step (tools/postlink.py: the cl-built
  patcher `tools/postlink/postlink.c`, then the cl-built SecuROM pass `tools/securom/securom.c`), with every dual and equivalent function from `src/` through the SecuROM pass, and has to be the compact exe
  (`link/gta_sa.sha256`): it only ends in `matches` if it is. **Normal**, `build/gta_sa_normal.exe`, is LINK's link
  as it is, with no pass, and isn't checked. `build.py --compact` makes only the compact exe. GNU ld linked the build
  by a script until #4477, and #4478 retired it.
- `try-func.py --all` compares every function the matching link places from `src/` (LINK's map, one name an address:
  `tools/placed.py`) against `build/gta_sa_original.exe`: matching ones byte for byte, equivalent and dual ones
  (`tools/securom/securom.csv`) instruction by instruction where SecuROM rewrote them, and dual ones' VC10 side
  against the Steam exe where it and `deps/vc10` are.
- `build.py --nonmatching` links everything in `src/` with LINK, wherever it lands; there's nothing to compare.
- `check-relocation.py` links the matching build again by LINK with a padding object after each object, and every
  byte of the moved exe has to be the original's or a pointer that moved with what it points to: the game can move,
  which the non-matching build and a mod need ([decompiling.md](decompiling.md#non-matching-builds)).
- `link/gta_sa.rsp` is what LINK links by, the order's source of truth; the sha256 proves it. `link7.py
  --check-response`, which held it to an order derived from `config/matched/` and `config/data/`, was gate 6 until
  #4886.
- `gen-ide.py --check` also holds `link/lib/`'s archives (their own source since #4817) to the Matching units of
  `ide/vs2025/`'s renderware, zlib and libpng projects (archives.problems; `link7.py --check-response` did until #4886).
- `gen-ide.py --check` says whether `ide/vs2025/`'s projects, the canonical ones (#4817), have every file of `src/`
  as an item and nothing that isn't there, and whether the other IDEs' projects and `ide/matching.targets` are what
  gen-ide.py derives from them ([ide/README.md](../ide/README.md#keeping-them-current)). tools/build.py compiles the
  units those projects have, with their compilers, flags and precompiled headers (`tools/project.py`), so a file
  missing from them isn't compiled by any build. It also
  checks libjpeg's and libpng's patched copies, `thirdparty/prepared/`, which build.py and the IDEs' Matching compile
  (upstream's with `thirdparty/patches/` applied, written by `tools/libsource.py`, #4817).
- `check-build-tools.py` says whether every file of `tools/` is in one group of [tools/README.md](../tools/README.md),
  and whether the build's tools (its first group) still import and run only each other.
- `securom.py --check-tool` runs the build's SecuROM pass, the C program `tools/securom/securom.c` (capstone's C
  library, `thirdparty/capstone-5.0.9`), and securom.py's own pass over the patcher's output of the last build's link,
  and exits 1 unless the two give the same exe and the same text to ML, byte for byte (#4822).


Two pull requests can each pass and still break `main` together, so check `main` after a burst of merges.

## Landing pull requests

The maintainer squash-merges each pull request, one commit per pull request with its title and number, after squashing it onto
the current `main` locally and running [the checks](#before-a-pull-request) on the result. Several can be checked together:
stacked one after another on `main`, checked once at the tip, then merged in order, each merge checked to leave `main` equal to the
tree that was checked.

- **Conflicts are the maintainer's.** They're resolved on the pull request's branch, as a merge commit with `main` whose tree is
  the one that was checked, so the merge brings exactly that. A branch stacked on one that has already landed is applied from its
  own commits only.
- **What's checked by hand:** pull requests that change more than `src/`, `asm/` and `docs/`,
  and any with equivalents outside `tools/securom/rewritten.csv` or FAKEMATCHes without a
  `cleanup` issue.
- **Pads tuned by the maintainer:** some functions only keep their registers with a pad of declarations ahead of them (PedGroup.cpp's
  #1602, Camera.cpp's #2103, #2205 and #2482), and a header change elsewhere can flip them. A pull request that does is still welcome: say so in its
  body, and the pad is re-tuned when it lands.

Once `verify.yml` is switched on, its `gates` check runs [the checks](#before-a-pull-request) on each pull request; until
then nothing runs on a pull request, and the checks you ran are what it's trusted on. `report` runs on `main` after each
merge.

## Pipelines

`.github/workflows/report.yml` runs on every push to `main`, on a GitHub-hosted runner (`ubuntu-24.04`): it builds the game, checks that
the compact exe is byte-identical to the original,
runs `try-func.py --all`, links the non-matching build and uploads the progress report. The site's fuzzy figure counts a
draft by how much of its code is the original's, compared instruction by instruction with addresses left out, so a draft
a few bytes off counts nearly in full and one far off counts little. A build that
stops matching reports nothing, and decompilati.onl only imports successful runs on `main`: its GitHub App fetches the
`compact_report` artifact, so the workflow holds no key of the site's. If pipelines stop working,
`tools/post-report.py` sends the report from a maintainer's computer.

`.github/workflows/verify.yml` runs every one of [the checks](#before-a-pull-request) on a pull request
(`pull_request`, the pull request merged into `main`), also on a GitHub-hosted runner, as one job and check, `gates`,
that fails if any of them does: that's the check branch protection requires. It needs no secrets, so a pull request
from a fork is checked the same as one from a branch here. A pull request that only changes `docs/` skips the build,
and `gates` still reports a success for it. `check-relocation.py` reads the original's bytes from
`deps/compact/gta_sa_compact.exe`, which no download has: the job copies the compact exe there once it has matched its
sha256. The count windows are held to `tools/count-windows.csv`, `main`'s room within two symbols either way: a pull
request may widen a window, and one that narrows one (by the maintainer's ruling) writes the file again with
`count-windows.py --shifts -2:2 --write tools/count-windows.csv`. The workflow is switched off until the maintainer
runs `gh workflow enable verify.yml`.

Both start with `.github/actions/toolchain`: Nix (`cachix/install-nix-action`) and `nix/ci-shell.nix`, which is pinned to
`devenv.lock`'s nixpkgs and has only what the build runs (wine, Python with `pefile` and `capstone`,
`unzip`; GNU ld for mingw until #4478), so the pipelines build with the same wine and Python as `devenv shell` does, all from cache.nixos.org; then
the public [gtasa-buildtools.zip](../README.md#2-the-toolchain-in-deps-one-of-three-ways), checked against
`tools/deps-zip.sha256` and unpacked at the root, as the README's way (a) does. The zip is kept in the Actions cache by
its sha256, so a run doesn't download it again.

`build.py` keeps assembled objects by content in `$GTASA_OBJ_CACHE` (`/tmp/gtasa-obj-cache` in the pipelines), so a run only
assembles what's new. Objects only go in after a build has matched. What `cl` compiles is kept the same
way, in `compiled/` under that cache or in `build/compiled` without one, and a file only recompiles when it, a header it reaches
or a file its extra flags force in (`/FI`) changes. Only `build.py` compiles into `build/src`: every other tool compiles into a
folder of its process's own under `build/tmp`, so runs at once can't cache each other's objects, and `tools/verify-cache.py`
compares what the cache holds for the tree with fresh compiles. The cache
can be deleted at any time, and is only ever slower without it. In the pipelines it goes in the Actions cache, keyed by
`tools/deps-zip.sha256` and a hash of `src/`, `asm/`, `thirdparty/`, `config/` and `tools/`: `report` restores the newest
one for the toolchain and saves its own once the build has matched, and `verify` only restores `main`'s, never saving, so
nothing a pull request builds reaches another run and pull requests' entries don't push `main`'s out of the cache's 10 GB.
A run with no cache (the first, or after the toolchain zip changes) assembles and compiles everything.

## Written records

| Where | What |
|---|---|
| [decompiling.md](decompiling.md) | What's true now: the process, and the symptom tables |
| [symptoms/](symptoms/README.md) | New findings, one dated file each, folded into the tables from time to time |
| [journal/](journal/README.md) | What was done and decided, one dated file per entry. It's history, and doesn't get rewritten |

Mark anything not yet verified as **unconfirmed**, and say how it could be verified.
