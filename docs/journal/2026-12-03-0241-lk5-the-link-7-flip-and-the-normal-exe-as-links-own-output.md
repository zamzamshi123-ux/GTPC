# 2026-12-03: the LINK 7.0 flip: build.py's link is LINK's, and the normal exe is LINK's own output (#4477, #4822)

**Done:** this redoes #4308 on current main rather than merging it (it was 4 commits behind #4422, #4816, #4817 and the IDE
redesign of #4839). It's the first build with no order emulation: since #4864, `link7.py --matching` matches (copies
out of order 0, residue 0 bytes).
- `tools/build.py`: `LINK7_BY_DEFAULT = True`. `build.py` links with LINK 7.0 from link/gta_sa.rsp, and so does
  `build.py --nonmatching`. `--ld` gives GNU ld's link until #4478; `--link7` is still accepted.
- **The Normal ruling** (user, 2026-12-02, #4822: the Normal exe "just builds and links everything and doesn't care
  about matching"): `build/gta_sa_normal.exe` is LINK's own link (build/link7/gta_sa.exe) copied, with none of
  postlink.py's passes and no check. config/gta_sa_normal.sha256 and `--normal-sha256` are gone; #4477's "rewrite the
  Normal sha256" is superseded by the ruling. With `--ld`, ld's raw link isn't an exe, so it still gets every pass but
  the SecuROM one and `postlink.check_normal`, with no sha256. `link7.py --matching` and its `--compiled
  --only-passes` (VS.NET 2002's post-build step) do the same. `postlink.py --normal` keeps only the check.
- **Compact** is unchanged: postlink.py's passes on LINK's exe (the dump's IAT, delay names, debug records, the SecuROM
  pass with securom.py, the header, the file's end), held to config/gta_sa.sha256.
- CI: verify.yml's sha256 step checks the compact exe only. Its LINK `--nonmatching --check` step first runs `build.py
  --nonmatching --ld --link-only`, since `--check` compares with ld's non-matching link. report.yml's two LINK steps
  (allowed to fail) go, because its `build.py` and `--nonmatching --link-only` steps are now LINK's.
- IDE: ide.py's Matching is `build.py` alone (it reads the constant). gen-ide.py regenerated: only VS.NET 2002's
  post-build description changes.
- Docs: README, CONTRIBUTING, docs/workflow.md (the gate list gains `--nonmatching --ld --link-only`),
  docs/decompiling.md, ide/README.md, tools/README.md, ROADMAP.md.

**Gate lines from now on:** `build.py` ends in `matches` (LINK). `build/gta_sa.exe` and `build/gta_sa_original.exe`
start 23343eaae1b8ec10, and the normal exe has no gate. `try-func.py --all`: 0 failed. `build.py --nonmatching
--link-only`: built (LINK). `build.py --nonmatching --ld --link-only`, then `link7.py --nonmatching --check`: exit 0.
`check-relocation.py`: 0 bytes. gen-ide `--check`, check-build-tools, count-windows `--check`.

**Next:** #4822's remaining Compact passes, and #4478 (retire ld's matching link and the asm/ files only it needs).
