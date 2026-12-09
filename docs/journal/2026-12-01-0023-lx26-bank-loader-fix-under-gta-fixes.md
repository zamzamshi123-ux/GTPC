# 2026-12-01: the bank loader's race fix moves from GTA_PORT to GTA_FIXES (lx26, #4677)

**Done:**

- The user's ruling (2026-12-01): fixes of PC's own bugs go under `GTA_FIXES`, not `GTA_PORT`, so any non-matching
  build can turn them on or off. mx6's fix of `CAEBankLoader::readAudioStreams` (#4690: the requests served oldest
  first, the channel's status read once a pass) is such a fix, a race PC has too: its six `#if defined(GTA_PORT)` arms
  are `#if defined(GTA_FIXES)` now, the original in each `#else` as before. docs/linux-port.md says so.
- The switch itself (CMake's `GTASA_FIXES`, on by default in the ports; `build.py --nonmatching --fixes`,
  `link7.py --nonmatching --fixes`, `modern.py --fixes`) and the docs' list of fixes (docs/decompiling.md, "Fixes
  (GTA_FIXES)", which lists this one) came with #4676's pull request (#4693).
- The matching builds never defined either switch, so their bytes don't change.
