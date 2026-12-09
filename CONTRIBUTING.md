# Contributing

The code is split into chunks, one per source file, each a
[GitHub issue](https://github.com/Almamu/gtasa-pc-matching/issues?q=is%3Aopen%20is%3Aissue%20label%3Adecomp-chunk%20sort%3Acreated-asc)
with a checklist of its functions. Anyone, person or AI agent, can pick one up. [docs/decompiling.md](docs/decompiling.md)
has how it's done, [docs/workflow.md](docs/workflow.md) how the work is organised, and
[docs/contributing-with-agents.md](docs/contributing-with-agents.md) the short path for working with an agent.

## Rules

- **Sources.** Code and data may only be copied from the Android decompilation and its migrated IDA database. Everything
  else comes from reversing this binary. Don't look at other GTA decompilations or reimplementations.
- **The build has to match.** `tools/build.py` has to end in `matches` on every commit: the compact exe byte for byte
  the original. The normal exe (no SecuROM pass) is LINK 7.0's own link and isn't checked. Whatever it places from
  `src/` counts as matching: the build is the record (`tools/try-func.py SOURCE` compares a file's functions with the
  original's as you work). Code that works but doesn't match yet goes in `#ifdef NONMATCHING` with a comment saying what
  differs: it stays in `src/`, as there's no separate folder, and goes only in a build that defines NONMATCHING.
- **Workarounds are marked.** Code that matches but probably isn't what the original said gets a `// FAKEMATCH (#N): <why>`
  comment and a `cleanup` issue to find the natural form. Pointer arithmetic and `__asm` are the usual suspects, and
  [docs/decompiling.md](docs/decompiling.md#workarounds) has the rest. It's fine to merge: the function counts as matching,
  and the issue keeps the debt visible.
- **Readable is enough** (maintainer, 2026-11-24): right bytes and readable code are enough; how the original's text
  looked doesn't matter. A plain form a person would write (an extra local, a cast, a statement or declaration order,
  brackets, an early return, a `do {} while`, an inline's expansion written out in a function body) needs no FAKEMATCH
  tag, even where libGTASA or Android says the original differed. Only unreadable workarounds stay tagged: pointer
  arithmetic or raw offsets for members, `__asm`, `volatile` reads, pads, probes, dead code or always-true tests that
  exist only to steer the compiler, `goto`s that only shape code, and forms a reader can't follow without the comment.
  Inlines outside their own header stay tagged too, readable or not: "inlines outside of their own .h are most likely
  wrong and will impact counts in the normal build" (maintainer, 2026-11-24). That covers a local copy of a header
  inline in a .cpp or .c, an inline living in another header, a variant or unbracketed copy of an inline or macro, and
  an invented static inline helper standing in for one.
- **Names stay honest.** Use the original's name wherever Android's source, libGTASA's DWARF or the RenderWare SDK has one. Where none is known, give it a name that fits, in the code's existing conventions, based on what the code does with it, and mark it with a comment such as `// real name unknown: named from its use in CFoo::Bar (was unk_8a1234)`, keeping the old address. A real name always replaces an invented one when it turns up (#3299).
- **Class membership needs no tag.** A function written as a member of the class whose fields it uses stays a member,
  with no FAKEMATCH tag or issue, unless Android says otherwise or there's strong evidence of another arrangement:
  membership can't be validated either way (maintainer, #3296 item 1).
- **One-column macros need no tag.** An expression libGTASA's line table puts on one column may be written as a macro
  without a FAKEMATCH tag, as long as the macro's name follows the naming rule above (maintainer, #3296 item 9).
- **Inline bodies stay with their class.** An inline body lives in its class's own .h or .cpp, never in another file
  (maintainer, #3045).
- **Line layout isn't tagged.** Formatting will come from an autoformatter, so a form that differs from the evidence
  only in how its lines are laid out needs no FAKEMATCH tag (maintainer, #3296, #3437).
- **Live code over dead pads.** Live code that does a pad's job is preferred to a dead pad, as long as it adds no noise
  (maintainer, #2726).
- **Accepted as the original's.** These forms get a plain note, not a FAKEMATCH tag (maintainer, 2026-11-20, #3296):
  - a plain form libGTASA can't tell from Android's (identical splice, or the row-less room it needs) where cl rejects
    every other plain form tried (U);
  - one of two or more plain forms that give identical bytes, with the alternatives named (T);
  - a stand-in for text neither binary can recover, like #533's `throw()`, including dead code or a dead store the PC
    binary proves was there, where mobile compiled it out or the code is PC-only (K; extended 2026-11-20, #3523);
  - a placeholder stub with some evidence, named under the naming rule (ST);
  - a one-column macro whose body is shaped for the bytes (ruling 9 covers the body too, M9);
  - the plain parts of RW D3D9 code read off the SDK object;
  - brackets in PC-only code, where no column can exist;
  - a form where PC's own code excludes mobile's (RV), mobile edited the function there (ME), or libGTASA's RW build
    isn't PC's SDK object (RW);
  - a bracket libGTASA's columns can't see (UB), and a local Android declares and never uses, used as PC's (VL).

  PC-only code where the tagged form is plain and every other plain form measured differs (P1, #3513), and a statement
  the asm executes exactly (S1, #3514), are the same. Pads, dead blocks kept only for C1/C2 numbering, volatiles, invented helpers and forms the
  evidence contradicts stay tagged.

## Adding, moving or removing a file

`ide/vs2025/`'s Visual Studio projects are the build's source (#4817): every build (tools/build.py, and every IDE's
Matching and Normal) compiles the units they list, with each project's compiler and flags and each unit's
precompiled header. To add a file:

1. Add it to its project: `gtasa.vcxproj` for the game, `renderware.vcxproj` for RenderWare. In Visual Studio 2022 or
   2026 that's Add > Existing Item on the folder's filter. Without it, write the `<ClCompile Include="..\..\src\...">`
   (or `<ClInclude>`) item into the `.vcxproj` and its `.filters` by hand. A new file gets the project's definitions:
   for a game `.cpp`, cl 13 with the game's switches and `/Yu` of `Game/precompiled.h`.
2. Run `python3 tools/gen-ide.py` and commit what it writes (vs2010, vs2005, vs2002 and `ide/matching.targets` are
   derived from vs2025's projects). `gen-ide.py --check`, a gate, fails when a file of `src/` isn't in a project.
3. For the matching link, place the file's first function or datum in `config/`, then
   `python3 tools/link7.py --write-response` gives its object a place in `link/gta_sa.rsp`. A RenderWare unit also
   goes into its archive's `link/lib/<archive>.rsp`.

Don't give a file per-file settings to make it match: a file that matches only under other flags is a clue to its real
source. Precompiled headers are the exception the maintainer ruled on (the no-PCH exception, #3750, and the other
headers, #3751): changing a unit's `PrecompiledHeader` or `PrecompiledHeaderFile` needs the measurement and
evidence those rulings ask for, written as an XML comment on the item, like the entries already there.
Removing or renaming a file goes the same way: change the project, run gen-ide.py, and fix the response files.

## Claiming work

Comment on the issue before you start, saying what you're taking. The whole chunk is preferred, as its functions tend to
share classes and data, but a few functions are fine: name them so others can take the rest. If you stop partway, say
what's done and what's left. An issue claimed in its comments is taken, unless the claim has gone 6 hours with no activity
([claims](docs/workflow.md#claims)), so comment from time to time if it takes longer than that.
`cleanup` issues are claimed the same way.

Only the game and RenderWare get decompiled. Libraries (D3DX, libjpeg, libpng, zlib, QuickTime and the C runtime) are to
be imported, so they have no issues.

## Pull requests

Work on a branch from `main`, with one pull request per chunk or part of one. The `gates` check (`verify.yml`, once it's switched on) runs them on GitHub's machines too, and the build takes a while there, so run [the checks](docs/workflow.md#before-a-pull-request) first, `tools/check-relocation.py` and `tools/link7.py --check-response` among them. The
maintainer takes it from there, including any conflicts with `main`, so once it passes you can move on. Say which functions matched, which you
left and why. Use `Refs #N` for part of a chunk and `Closes #N` only when every function in it matches.

[tools/README.md](tools/README.md) says what each tool is for. The build's own are its first group, which
`tools/check-build-tools.py` keeps from importing or running the others: run it if you add a tool or change what one
imports or runs.

A pull request that adds or changes a fix under `GTA_FIXES` (a bug of PC's own) or `GTA_PORT` (a port behaving like PC)
also updates the wiki's [Fixes](https://github.com/Almamu/gtasa-pc-matching/wiki/Fixes) or [Port fixes](https://github.com/Almamu/gtasa-pc-matching/wiki/Port-fixes) page: the symptom, the cause, the fix,
where it is, the pull request and issue, and how it was checked.

Anything new you learn goes in a new dated file in [docs/symptoms/](docs/symptoms/README.md), not in `docs/decompiling.md`,
so that pull requests don't conflict. The files get folded into it from time to time. Each piece of work also adds an entry
to [docs/journal/](docs/journal/README.md), the log of what was done and decided.
