---
name: match-chunk
description: Pick up one decomp-chunk issue of this repo (a source file's functions, still in assembly) and translate them to byte-matching C++ or RenderWare C, ending with a ready-to-open PR. Use when asked to decompile, match or take a chunk, an issue number, a source file or a function of GTA San Andreas PC.
---

# Decompiling a decomp-chunk issue

Each `decomp-chunk` issue is one source file and its functions, listed as a checklist. This skill gets you from the issue
number to a pull request; [docs/decompiling.md](../../../docs/decompiling.md) has the process and what's known about the
compiler.

## 0. Before anything else

Read [CONTRIBUTING.md](../../../CONTRIBUTING.md) and [docs/decompiling.md](../../../docs/decompiling.md), once per session,
with [docs/workflow.md](../../../docs/workflow.md) for how claims work, and when a function won't match search `docs/decompiling.md` and `docs/symptoms/`, where new findings wait to be folded in.
The source rule there is absolute: only the Android decompilation (`../gtasa-android`) and its IDA database may be copied
from. Never search for or open another GTA decompilation or reimplementation, and pass that on to any agent you start.

Run `python3 tools/build.py` once and check it ends in `matches`. It needs `deps/` (`tools/extract-deps.sh`, or the zip from
`tools/package-deps.py`), but not the game. If it doesn't match before you've changed anything, stop and say so.

## 1. Get the chunk

```sh
gh issue view <N> --json title,body,comments
```

The body lists the functions with their address and size. It's a snapshot: a function LINK's map of the matching
link places from `src/` (`python3 tools/placed.py`, after a build) is already done, so skip it. Read the comments, and leave alone anything someone else has claimed.

## 2. Claim it

Comment before starting, naming the whole chunk or the functions you take, and work on a branch from `main`:

```sh
gh issue comment <N> --body "Taking the whole chunk."
git switch -c chunk-<N>-<name>
```

A claim expires after 6 hours with no activity. If you're taking longer, comment on the issue saying where you are before
the 6 hours are up, and keep doing so, or anyone may take it from you.

## 3. Work through the functions, in address order

For each function:

1. Read `asm/text/<address>_<name>.asm`, and its callers and callees where that helps. If `../gtasa-android/src` has the
   function, start from it, but it's a different compiler and ABI: the asm decides, and every offset has to be checked.
2. Write it in `src/<unit>`, the unit from the issue's title. Declare what it uses, in a header shared by the chunk once
   there's more than a little of it. Globals can be defined with their original initial value, and the asm's copy stays the
   one that's linked. Declare every virtual function of a class, as vtables are compared entry by entry.
3. Compare until it matches. Run it with no address to get the decorated name:
   ```sh
   python3 tools/try-func.py src/<unit>
   python3 tools/try-func.py src/<unit> <address> --symbol '<decorated>'   # the map's name is the default
   ```
4. Read the listing of where each reference went, as a placeholder label can't be checked for you.
5. Once it matches, take its asm away and put its object in `link/gta_sa.rsp` where the asm's was (if its file is new,
   add it to the canonical projects too: `ide/vs2025/`), then `python3 tools/build.py` has to end in `matches`. The build
   is the record: `--accept` went with `config/matched/` (#4886).

A failed compile is reported as a failure: never trust a result from one. When a function's close, the near-miss table in
[docs/decompiling.md](../../../docs/decompiling.md#closing-a-near-miss) says which lever fits which kind of diff, and
`--frame` and `--flags` help. If it comes down to inlining, [the logging compiler](../../../docs/decompiling.md#the-logging-compiler)
(`tools/logging-cl.py`) shows the inliner's decision and scores. After about 15 tries,
make it a draft and move on.

If it won't match after real effort but you understand it, wrap it in `#ifdef NONMATCHING` with a comment saying what
differs, and move on. It stays in `src/` next to the code that matches, as there's no separate folder for drafts. The asm
stays too, and only a build that defines NONMATCHING uses the draft (`try-func.py --flags /DNONMATCHING` compares it), so
check it still links:
`python3 tools/build.py --nonmatching --link-only` (LINK links it from `link/gta_sa.rsp`: a name it says is missing has to be defined in `src/`: there are no alias rows since #4869, #4873). If
you don't understand what it does, leave it alone and say so.

If what differs is only in bytes the crack rewrote (`tools/securom/rewritten.csv`: swapped base and index, a long `push` of a
small value, other padding, a short `je`, junk after a `ret`), take the `#ifdef` away and record it with `--equivalent`,
which writes its row of `tools/securom/securom.csv`. It's checked instruction by instruction there, and the build links it
through the SecuROM pass
([docs/decompiling.md](../../../docs/decompiling.md#equivalent-functions)). If `tools/securom/steam.csv` has a row for it and
`tools/dual.py src/<unit> <address>` says `dual`, record it with `--dual` instead
([dual matches](../../../docs/decompiling.md#dual-matches)).

Code that matches but probably isn't what the original said is a FAKEMATCH. Big candidates are pointer arithmetic where
there should be a member or an array, and `__asm` blocks or macros. An extra local, a cast, an odd copy, a statement order
that only works one way or a `goto` count too. Tag every one, as it's easy to under-report them. They're fine to accept,
as long as each has an issue:

```sh
gh issue create --label cleanup --title "FAKEMATCH: <function> <what>" --body "<the workaround, what the original does, what you tried>"
```

Then mark the code with `// FAKEMATCH (#<issue>): <why>`, and keep trying for a natural form first: don't bend the code
into nonsense to reach a match.

Names: use Android's (or libGTASA's DWARF, or the RenderWare SDK's) where they have them. Otherwise give a name that fits, following the code's conventions (`m_`/`ms_` with type prefixes, `PascalCase` functions, RW's own style in RW files), based on what the code does with it, with a comment at the declaration saying the real name is unknown and giving the old placeholder, e.g. `// real name unknown: named from its use in CFoo::Bar (was unk_8a1234)`. Don't invent class membership or types beyond the evidence.

## 4. Verify

```sh
python3 tools/build.py                    # must end in "matches": the compact exe
python3 tools/try-func.py --all           # everything accepted still compares clean
python3 tools/build.py --nonmatching --link-only   # the drafts link
python3 tools/check-relocation.py         # the game still moves
python3 tools/link7.py --check-response   # link/'s response files are what config/ and the projects give
python3 tools/count-windows.py --shifts -2:2 --check tools/count-windows.csv
python3 tools/gen-ide.py --check          # the IDE projects, if you added, moved or removed a file
python3 tools/report.py --summary
```

`docs/workflow.md` has the full gate list. What's compiled, and how, is `ide/vs2025/`'s projects' (#4817): a new
file of `src/` is added to `gtasa.vcxproj` or `renderware.vcxproj` (CONTRIBUTING.md, "Adding, moving or removing a
file"). A unit's compiler flags and precompiled header are its project's settings, not something to change to make a
function match.

## 5. Write down what you learned

Anything new (compiler behaviour, a technique, a fact about the game or the tools) goes in a new file in `docs/symptoms/`,
one finding each, never in docs/decompiling.md itself, so that parallel work doesn't conflict. Name it from
`date -u +%Y-%m-%d-%H%M`, never a date you work out, and give it a `Family:` line, as its
[README](../../../docs/symptoms/README.md) describes. Only write what you saw happen, with the code that shows it.

Then add an entry to `docs/journal/`, named the same way: what was done, what was learned, what was decided and why, and
what's next ([README](../../../docs/journal/README.md)).

## 6. Commit and open the PR

New commits, no amend, no force-push, and never commit to `main`. Start the title with the issue number (`#142: ...`). The body says which functions matched, which you left
(one line on why each), the FAKEMATCH issues it opened and that the checks passed. `Refs #N` for part of a chunk, `Closes #N` only when every function in
it matches. Don't write "close #N" in a sentence meaning the opposite, as GitHub closes it anyway. Nothing runs on the
pull request, so the checks above are what it's trusted on. The maintainer squash-merges it, resolving any conflicts with `main`,
so stop at the open pull request, leave it alone and move on, and open it as a draft if it isn't finished.
