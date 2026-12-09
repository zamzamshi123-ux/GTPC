# 2026-11-16: lib8, zlib, libpng and libjpeg vendored in thirdparty/ (#2745)

**Done:** the three open-source libraries the build compiles are committed under `thirdparty/`, as gtasa-android has
them, instead of being read out of tarballs in `deps/` (the user's request). Nothing of them is downloaded any more.

- **thirdparty/zlib-1.1.3** (23 files), **thirdparty/libpng-1.0.12** (17) and **thirdparty/jpeg-6b** (47): each
  release's sources that `config/libraries/<library>.csv` has members of, the headers they include and the licence,
  byte for byte upstream's, plus a `VENDOR.md` (URL, sha256, what was taken and left out, licence, "our changes:
  none"). They were taken from the tarballs in `deps/`, whose sha256s were the ones `config/libraries.csv` had. zlib's
  23 files are also byte-identical to gtasa-android's; Android's jpeg-6b differs from upstream only in the four files
  its patches and `jconfig.h` touch.
- **Patches** moved from `config/libraries/libjpeg/` and `config/libraries/libpng/` to `thirdparty/patches/jpeg-6b/`
  and `thirdparty/patches/libpng-1.0.12/`, unchanged. They stay patches, applied in memory at build time, so the
  folders stay upstream's and the vendor script can diff them with the release as they are. They sit under
  `thirdparty/` as Android's do, next to the files they change; `config/libraries/` keeps only the placement rows.
- **tools/libsource.py** reads the folder's `.c` and `.h` files instead of the tarball's, and the patches from
  `thirdparty/patches/<folder>/`. A `config/libraries.csv` row whose path starts `thirdparty/` is a source library;
  its sha256 is empty, since `tools/vendor-thirdparty.py` is the check now.
- **tools/vendor-thirdparty.py** takes release tarballs as arguments, tells each by its sha256, reads the listed files
  out of it with tarfile (nothing extracted or run) and diffs them with the folder, naming any file that differs, is
  missing or isn't upstream's; `--update` writes them instead, keeping `VENDOR.md`.
- **fetch-deps.sh, extract-deps.sh, package-deps.py** no longer have the three tarballs, so the CI zip needs no new
  upload for them. `.gitattributes` has `thirdparty/** -text`, so a Windows checkout keeps them byte for byte.
- **docs/third-party.md** says what's vendored and what stays in `deps/`: VS.NET 2002's CRT, the DirectX 9.0b SDK's
  `d3dx9.lib` and the QuickTime 6 SDK's `qtmlClient.lib`, proprietary SDK binaries that can't be committed.

**Learned:** the object cache key is every prepared file's contents, so vendoring fewer files than the tarball had
(no `gzio.c`, `pngpread.c`, ...) gave new `compiled-<key>` folders, but the same code: the build still matches.

**Next:** nothing. CI runs main's tools, so this pull request is checked with the tarballs until it's merged.
