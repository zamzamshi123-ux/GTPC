# 2026-11-24: dbg, LINK 7.0 links with /DEBUG as the original did, and postlink.py zeroes its records (#3736)

**Job:** the maintainer approved (2026-11-24) linking with `/DEBUG`, as the original was linked. dat2 found that
asm/'s 858380 (0x1c zeros) and 88df44 (0x6c zeros) are a `/DEBUG` link's debug directory and CodeView record, both
zeroed after the link, and that LINK 7.0 needs MSOBJ10.DLL for `/DEBUG`
([dat2's entry](2026-11-24-0125-dat2-rdatas-last-game-blockers-and-the-debug-records.md)).

**Done:**
- *deps.* `tools/extract-deps.sh` asked the installer for `COMMON7/IDE/MSOBJ70.DLL`, which VS.NET 2002 doesn't have,
  so nothing came out. It now takes `MSOBJ10.DLL` from there (73,728 bytes, sha256 b5c31f9e...) and copies it into
  deps/vc7/BIN with MSPDB70.DLL. `package-deps.py` packs the whole of deps/vc7/BIN, so the zip has it once it's packed
  again. link7.py stops with a message naming extract-deps.sh when it's missing. check-build-tools.py checks tools/
  only and has no list of deps/ files, so it didn't change.
- *link7.py.* It links with `/DEBUG /PDB:<name> /PDBALTPATH:build\link7\<name>`. The PDB goes next to the exe in
  build/link7. A relative `/PDB` puts the PDB's full path in the record (`Z:\home\...` under wine), which depends on the
  checkout. LINK 7.0 takes `/PDBALTPATH` (it's in LINK.EXE's option strings, not in its help), and the record holds
  that string as it is. The name is `gta_sa` (or `gta_sa_nonmatching`) padded with `_` so that the path is exactly 80
  characters: the record is then 0x69 bytes, as the original's was. 858380's and 88df44's asm/ objects are in
  SKIPPED (left out of LINK's inputs and of check_nonmatching), and the `.rdata$debug` stand-in for 88df44 is gone.
  ld's matching build is unchanged: it still takes both from asm/.
- *postlink.py.* A new pass, debug records, after delay names: it zeroes the debug directory the data directory
  points to and what its entries point to. ld's link has no debug directory, so it does nothing there. The header pass
  then writes the game's data directory, which has none.
- *ide/.* The VS2002 project's gtasa.vcproj is a Makefile project that runs link7.py, so it gets `/DEBUG` from
  link7.py. There's no VCLinkerTool to change, and gen-ide.py's output is the same.

`link7.py --emulate-order --compare` (origin/main 7e6e744a3 / with this, and again rebased on 8a7ce301d): the same,
.text 9.17% (first drift 460630), .rdata 97.08% (first drift 88e498, TaskCar.cpp's EH table, #3750), .data 100%,
everything else 100%. LINK's debug directory is at 858380, and the CodeView record (0x69 bytes) at 88df44. After the
passes both are zeros.

**Left:** the deps zip must be packed again (`tools/package-deps.py`) and uploaded, so that a fresh unzip has
MSOBJ10.DLL. Without it, link7.py stops and says so. Nothing in CI runs link7.py.

**Learned:** LINK 7.0 has an undocumented `/PDBALTPATH`, and the CodeView record holds its string as given.
Without it, a relative `/PDB` puts the full path in the record.

**Gates:** all passed after the rebase on 8a7ce301d (build.py `matches`, original 23343eaae1b8ec10, patched equal,
try-func --all 0 failed, --nonmatching --link-only built, check-relocation 0 unexplained, link7.py --nonmatching --check
exit 0, gen-ide.py --check, check-build-tools.py 0 problems).
