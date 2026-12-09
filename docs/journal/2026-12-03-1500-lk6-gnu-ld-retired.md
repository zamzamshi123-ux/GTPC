# 2026-12-03: GNU ld retired (#4478, third of three)

**Done:** with securom.py's trial (#4866) and check-relocation.py's moved link (#4867) on LINK, nothing linked by ld
but `build.py --ld` and the comparison of `link7.py --nonmatching --check`. Both went, and with them:
- `tools/build.py`: no `--ld` (it says it's gone), `LINKER`, `LINK_FLAGS`, `LINK7`/`LINK7_BY_DEFAULT`, ld's non-matching
  link and its import libraries, `NONMATCHING_OUTPUT` (build/gta_sa_nonmatching.exe), nor the binutils prerequisite.
  `link_with_ld` is `write_script(files, placed, name)`: the objects compiled and readied, the script and its response
  file, for `link7.write_layout`'s map only. `script_lines` lost the non-matching branches (`fixed`, `padded`, the
  `.idata` block, `linked_library_rows`). `link()` is LINK's only, and leaves `build/link-failed` when LINK fails, as
  ld's did, so try-func.py still refuses to record against a failed link.
- asm/'s four files of the original linker's own bytes, which only ld linked (link7.SKIPPED left them out of LINK's):
  asm/rdata/00858380.asm (the /DEBUG directory), 00884c39_aC_1.asm (the padding after DELAYIMP's "d3d9.dll"),
  0088df44.asm (the CodeView record) and asm/data/008a5a4c.asm (the zeros before the .data group). build.py's
  `LINKER_WRITTEN` gives each its room in the script, so build/obj/gta_sa.map is the same but for their four rows, and
  build/gta_sa.symbols.txt loses only `aC_1`, IDA's name for the padding.
- `tools/postlink.py`: reads LINK's map only; `--normal`, `check_normal`, `securom_slots` and `is_link_map` went (the
  normal exe is LINK's own link since #4822's ruling). `tools/securom.py`: `apply(path, table, functions, sizes, ...)`,
  no ld map reader. `tools/link7.py`: `check_nonmatching` and its helpers (`section_anchors`, `ld_rooms`,
  `input_key`, inputs.txt, unexplained.txt) went; `--check` now says to use `--check-response`.
- binutils: out of devenv.nix, nix/ci-shell.nix, the toolchain action's version line and README's toolchain (Linux
  and Windows: no MSYS2 needed to build). No tool runs `i686-w64-mingw32-*`, and the Linux port's shell has its own
  toolchain. verify.yml's ld step is `link7.py --check-response`.
- **Kept, measured not to be ld-only:** thunks.py's thunk object and imports.py's table objects are in the script, and
  write_layout reads their names into build/obj/gta_sa.map: the compact exe's symbols file has the thunks from there
  (`CreateFileA` at 81e45a, `timeGetTime` at 8174f6), and link7.py's object order skips them by name. They go when the
  tools read LINK's own /MAP instead of the layout map (#4869).

**Gates from now on** (docs/workflow.md): `build.py` ends in `matches`; `build/gta_sa.exe` and
`build/gta_sa_original.exe` start 23343eaae1b8ec10; `try-func.py --all` 0 failed; `build.py --nonmatching
--link-only` built; `check-relocation.py` 0 bytes differing, 0 misaligned; `link7.py --check-response` exit 0;
`count-windows.py --shifts -2:2 --check config/count-windows.csv`; `gen-ide.py --check`; `check-build-tools.py`.
