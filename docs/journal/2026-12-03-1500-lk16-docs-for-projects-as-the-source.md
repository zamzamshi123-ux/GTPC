# 2026-12-03: the docs say the vs2025 projects are the source, and how to add a file (#4817)

**Done** (lk16, step (c) of "projects as the source", after (a) and (b)):

- CONTRIBUTING.md has a section "Adding, moving or removing a file". It covers adding the file to `gtasa.vcxproj` or
  `renderware.vcxproj` (Visual Studio 2022/2026's Add > Existing Item, or the item written by hand), then
  `gen-ide.py` for the derived projects, then `link7.py --write-response` and `link/lib/` for the matching link. A
  unit's precompiled header stays a ruled setting: it needs the rulings' evidence, as an XML comment on the item.
  Per-file flags otherwise stay out.
- ide/README.md says vs2025's projects are kept by hand and are the source, which settings mean what
  (`MatchingToolchain`, `AdditionalOptions`, `PrecompiledHeader`/`PrecompiledHeaderFile`/`ForcedIncludeFiles`,
  `ExcludedFromBuild`), and that gen-ide.py derives vs2010, vs2005, vs2002 and matching.targets from them. The tables
  name `ide\pch\` for the creators and the projects' flags for the libraries.
- README.md, docs/workflow.md (the gen-ide gate) and the match-chunk skill say the same. The skill's verify list is
  brought up to the current gates (its `link7.py --nonmatching --check` went with #4871). docs/decompiling.md notes
  where the no-PCH list went.
- gen-ide.py's, bss-order.py's and link7.py's texts no longer name build.py's lists or config/libraries.csv's flags.
  matching.targets' header comment changes with them.

**What's left in build.py and config/ about the build.** build.py holds no unit list, flag table or
precompiled-header list. It keeps the tool plumbing: the compile cache, PCH creation from the projects' Create
units, `PCH_UNIT` for `GTASA_PCH_FILE` experiments, the deps/ prerequisites list and the link and compare steps.
config/ holds what the projects can't express, which is about the original's addresses, not the build: matched/,
data/, libraries.csv's paths and sha256s with libraries/'s slots, functions.csv, the SecuROM, crack and Steam tables
and import-tables.csv. cfg1 (#4886) is emptying that part, and has already moved the patcher's data, the sha256s and
the count windows beside their tools.
