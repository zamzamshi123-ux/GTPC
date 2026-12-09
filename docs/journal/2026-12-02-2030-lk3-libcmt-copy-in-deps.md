# 2026-12-02: LINK's LIBCMT made once in deps/, not at every link (lk3, #4818)

Part of #3736 (lk2's inventory, item 6), on #4816's link/gta_sa.rsp. The user approved it on 2026-12-02 (#4818).
`link7.crt_library` wrote a copy of deps' LIBCMT.LIB with mbtoupr.obj's `.text` 4-aligned into build/link7/crt/ at
every link, so that `__mbctoupper` lands at 8370d0 as in the original.

**Done:**
- **tools/crt-library.py** writes that copy once, as `deps/vc7/LIB/crt/LIBCMT.LIB` (and LIBCMT.PDB next to it where
  it's there), with `--check`. extract-deps.sh runs it after VC7; README's way (c) says to run it; package-deps.py
  checks it before packing (the zip has deps/vc7/LIB, so it's in).
- link/gta_sa.rsp's `/LIBPATH:..\..\deps\vc7\LIB\crt`, and link7.py's non-matching link names it too: the link reads
  it and stops with a clear message where it isn't there (a deps zip from before #4818).
- **The zip**: rebuilt (82,188,325 bytes, sha256 cfa30304...), config/deps-zip.sha256 and README's size updated. The
  upload is the maintainer's (done). Cloudflare caches the plain URL for a year, so every download (README.md,
  .github/actions/toolchain, linux-port.yml, macos-port.yml) adds `?v=` and the first 16 characters of
  config/deps-zip.sha256; the sha256 check stays.

**Measured:** LINK's compact and normal exes are the same bytes as before (f266d2df..., 1f6afc80...).

**Rebased onto main by lk4 (after #4826 and #4837):** #4837 quoted the CRT's `/LIBPATH` (a folder with a space), so
`crt_library` keeps the quotes and `derive_response` strips them before making the path relative: on main, the
derived line came out as `/LIBPATH:..\..\:\home\...` and `--check-response` (and `--nonmatching --check`) failed.
