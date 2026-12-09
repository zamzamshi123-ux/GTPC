# 2026-12-02: build.py on real Windows, linked by LINK 7.0 (win3, #4713)

Follows win2's clang build on the same laptop (#4830): this ran the matching build, `tools\build.py`, on the user's
Windows 11 laptop (Spanish locale, no Visual Studio, no MSYS2, no wine), over ssh.

**Installed:** `capstone` 5.0.9 (approved by the user) in a venv, `C:\gtasa-test\tools\pyenv` (`py -3 -m venv`, the
laptop's own Python 3.10), by `pip install --no-cache-dir --only-binary :all: --require-hashes` with the sha256 PyPI
gives for `capstone-5.0.9-py3-none-win_amd64.whl` (`732cedbb...85d0`). Nothing in the system's site-packages. `pefile`
wasn't approved, so `try-func.py`, `check-relocation.py` and `count-windows.py` (which runs try-func) weren't run there:
each stops at `import pefile`. GNU ld (MSYS2) wasn't approved either, so build.py's default link stops at its
prerequisite check ("i686-w64-mingw32-ld isn't on the PATH"), and everything was linked with `--link7`.

**Ran,** from `git archive` of origin/main (549308339) with the `deps\` win2 copied:
- `build.py --link7` from scratch: every unit of `src\` compiled by cl 13 and VC6 natively, 82 asm/ files by ML, and
  LINK 7.0's link with the SecuROM pass, in 86 s (61 s again with nothing to compile). The compact exe is
  `f266d2df...2094` and the normal one `1f6afc80...a323`, the same bytes as the Linux `--link7` build of the same commit
  (which doesn't match config/'s sha256 on Linux either: LINK's function order, #3750/#3736). No game exe is in that
  `deps\`, so it doesn't list where it differs.
- `build.py --link7 --nonmatching --link-only` and `--nonmatching --fixes`: `built`; the exe differs from Linux's in its
  time stamp and debug GUID only (21 bytes), as two Linux links of it do.
- `link7.py --nonmatching --check` stops at "run tools/build.py first: ... it has to match", as without ld no build
  matches.
- The same build from a CRLF checkout (`git archive` with `core.autocrlf=true`, as Git for Windows checks out) in
  `C:\gtasa-test\win3\crlf repo (win3)`: the same exes' bytes, once the two fixes below were in.

**Found and fixed** (neither reached before, as no build here had a space in its path):
- ML runs itself again for each file of its command line after the first, with its own path unquoted: under a folder
  with a space, `MASM : fatal error A1000: cannot open file : repo` (a part of ML's path), and only the first file of
  each batch of 32 was assembled ("nothing was assembled for 73 files"). `vc7.assemble` gives each file an ML of its own
  when `deps\vc7` has a space in its path (natively that costs little). Wine's ML does the same from a Linux folder
  with a space (tried with two files: `cannot open file : only\BIN\ML.EXE`), so it's not only Windows'.
- `link7.py`'s `/LIBPATH:` for its patched `LIBCMT.LIB` was written to LINK's response file unquoted:
  `LNK1181: cannot open input file 'repo.obj'`. It's quoted now.

**Not fixed:** `docs/symptoms/` has file names of up to 230 characters, which Windows' 260-character path limit keeps
from being written under a folder of more than 28 characters (Expand-Archive failed on them in the folder above; Git for
Windows needs `core.longpaths`). README.md's Windows line says to clone with `-c core.longpaths=true`; the build reads
none of them.

**Left:** the default link with MSYS2's GNU ld, and so a matching exe on Windows and the gates that read one; `pefile`
for try-func, check-relocation and count-windows; the IDE projects' Compact and NormalMatching from Visual Studio.
