# 2026-11-23: tls, the build's tools apart from the decompiling tools (#3738)

**Done:** `tools/README.md` sorts every file of `tools/` into four groups: the build (16), getting the toolchain (6),
decompiling and checking (33), the project's upkeep (9). `tools/check-build-tools.py` checks that every file is in one
group and that no build tool imports or runs a tool outside its group. README, CONTRIBUTING, workflow.md's checks,
ide/README.md and ROADMAP point to it. No file moved.

The build's tools: `build.py`, `link7.py`, `ide.py`, `gen-ide.py`, `postlink.py`, `iat.py`, `securom.py`,
`securom_bytes.py`, `fix-pe-header.py`, `imports.py`, `thunks.py`, `libraries.py`, `libsource.py`, `archives.py`,
`coff.py`, `vc7.py`.

How the list was found, two ways that agree:
- **Read**: an AST walk of each tool for `import`/`from` at any depth (build.py imports securom inside `main()`),
  `importlib.import_module("x-y")`, and strings that are a tool's file name (`"fix-pe-header.py"` in build.py's
  subprocess call, `"build.py"`/`"link7.py"` in ide.py's steps). That's what check-build-tools.py does. Comments,
  docstrings and messages ("run tools/make-patch.py") aren't reaches.
- **Traced**: an audit hook (`sys.addaudithook` in a sitecustomize put first on `PYTHONPATH`, chaining to nix's own)
  logged every file of tools/ Python opened and every subprocess, through `build.py --link-only`, `ide.py build
  NonMatching` (`build.py --nonmatching`, then `link7.py --nonmatching`) and `gen-ide.py --check`. It opened exactly
  the 14 files of the list that were on main then; #3880 adds postlink.py and iat.py, which the read finds.

**Learned:**
- The one reach out of the group is `imports.py`'s `check()`, which imports `library-rows.py` to compare its tables.
  The build never calls it (the trace never opened library-rows.py), so it's allowed by name in check-build-tools.py's
  `ALLOWED`, with that reason.
- Nothing of the build reaches try-func.py, make-patch.py or dual.py: build.py only names make-patch.py in its messages.
- Besides these the build needs Python's `capstone` (securom.py), `deps/` and GNU ld.

**Decided:** a list and a check, not a `tools/build/` package with shims:
- `tools/build/` can't sit next to `tools/build.py`: `import build`, which 21 tools do (19 of them outside the build) with
  `tools/` on their path, would find the package before the module.
- Moving files breaks every path in the docs, the IDE projects (`ide.cmd` runs `tools\ide.py`), the pipelines,
  the journal (history, never rewritten), the skill and the open pull requests that edit build.py. Shims at the old
  paths would keep the commands but leave two copies of every name to keep straight.
- The list gives a builder the same short set, and the check keeps it true as tools change, which a move wouldn't.

**Next:** a builder's checkout could leave out everything but the first group (a sparse checkout of `tools/`), which
nothing needs yet.
