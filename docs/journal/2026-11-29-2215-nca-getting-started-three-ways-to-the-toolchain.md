# 2026-11-29: Getting started for everyone, three ways to the toolchain (nca)

## Done

The user wants the project open to anyone with a matching build. A fresh clone, followed only by its README, was
audited on Linux, and the Windows route read through (ide.cmd, ide.py, build.py's and vc7.py's Windows branches).

- **README.md**: "Building" became "Getting started": clone, then the tools that run the build (Linux with Nix,
  Linux without it, Windows), then the toolchain in `deps/` one of three ways ((a) the prepared zip, public at
  https://gtasa.alma.mu/gtasa-buildtools.zip (the user's decision), checked against `config/deps-zip.sha256`; (b)
  `tools/fetch-deps.py` and `tools/extract-deps.sh`; (c) your own copies, a table of each piece and where it goes),
  then the game files (none needed to build; which tool reads which), then the build and the IDE.
- **tools/fetch-deps.py**: the downloads in Python's standard library, so Windows has a route (`py -3
  tools\fetch-deps.py`) with no curl or sha256sum. The same list and sha256s as fetch-deps.sh had; a cut-off download
  resumes from `<file>.part`, a file with the wrong sha256 is fetched again, `--no-compact` leaves out the game file.
  `fetch-deps.sh` now runs it.
- **tools/extract-deps.sh**: says up front which of its tools are missing, and from which package; runs `python3` or
  `python`, whichever works (Debian has no `python`, Windows' `python3` can be the Store stub); unpacks `compact.rar`
  only if it was fetched; can run again (`deps/vc7` was a `mv -T` onto a full folder).
- **tools/build.py**: `DEPS` and `missing_prerequisites()`, checked at the start of `main()`: each missing piece of
  `deps/`, wine, GNU ld (for an ld link) and capstone, one line each. Before, a build with no `deps/` printed
  `wine: failed to open ...ML.EXE` for each of 82 asm batches. `tools/ide.py` takes the same `DEPS`, which gains the
  QuickTime 6 SDK, the WMF 9 SDK, ML, LINK, the Platform SDK and VC6's C2.DLL (its list had 7 of the 13).
- **config/deps-zip.sha256**: the public zip's sha256 (81,456,063 bytes, from the maintainer), which
  `tools/package-deps.py` now writes when it packs one, to be committed with each upload of a new zip.
- **.gitattributes**: `*.sh text eol=lf`, as Git for Windows' default `core.autocrlf` checks them out CRLF, which
  MSYS2's bash can't run.

## Learned

- Every download of fetch-deps is still up (2026-11-29). From the fresh clone, fetch-deps took the six big archives
  already here by link (checked by sha256) and downloaded the rest: VC6's three (575 MB from the Internet Archive at
  about 400 KB/s), Ogg Vorbis, EAX. The new `extract-deps.sh` unpacked them in 29 s (and again, as a rerun), and the
  fresh clone's first `build.py`, from nothing (new wine prefix, no compile cache), ended in `matches` in 3 min 49 s
  on 24 cores, `build/gta_sa_original.exe` 23343eaae1b8ec10.
- Gaps a newcomer hit, all fixed above or in the README: no step said to run fetch-deps before extract-deps; the
  README never said how to get devenv, nor what to install without it; ide.py's list missed two SDKs the build
  needs; nothing on Windows could fetch; extract-deps needed `python` and `unar` and couldn't run twice; no doc said
  which game file is for what (the build needs none; check-relocation.py needs the compact exe).
- `tools/check-build-tools.py` checks the tool groups of tools/README.md, not the toolchain: what's missing is now
  build.py's and ide.py's to say.
- nixpkgs' `7zz` has no RAR support (unfree), so `compact.rar` still needs `unar`.

## Next

For the maintainer: the repository's visibility, and the licensing
notes in the pull request.
