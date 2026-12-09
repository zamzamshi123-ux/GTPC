# 2026-12-04: the fixes are listed on the wiki (wiki1)

The maintainer chose the repository's GitHub wiki as the place that documents every fix (2026-12-04). It now has:

- **Home**: what the project is and builds (the matching exes through LINK 7.0, the IDE solutions, the Linux port,
  the clang Windows exes), with links to the pages below and to README, CONTRIBUTING, docs/workflow.md,
  docs/decompiling.md, ide/README.md and docs/linux-port.md.
- **Fixes**: the 19 fixes under `GTA_FIXES` merged so far, grouped (crashes and hangs, gameplay and AI, camera,
  timing and frame rate, audio, menus and files), each with the symptom, PC's cause, the fix, the file and function,
  the PR and issue, how it was checked and whether it's frame-rate related. Sourced from decompiling.md's table, the
  `GTA_FIXES` arms in `src/` and `port/`, and each PR's description.
- **Port fixes**: 20 fixes under `GTA_PORT` or in `port/` that make the ports behave like PC (CFileMgr handles above
  2 GB, the new ped's blend frames, the alias-safe matrix multiply, UV animation and pads on 64-bit, Im2D's depth for
  coronas and the HUD, the real-time shadow's orientation and pixel centres, fog, the EAX reverb, the skin reinstance,
  mode changes, the Win32 layer's invalid handles, libjpeg on 64-bit, the gamma lock, key bindings,
  DirectDrawCreateEx on x64).
- **_Sidebar**: Home, Fixes, Port fixes and the repository's docs.

decompiling.md's Fixes section and linux-port.md point to the pages, and CONTRIBUTING.md asks a PR that adds a
`GTA_FIXES` or `GTA_PORT` fix to update the wiki. The per-frame countdowns that still drop fractions of a millisecond
(#4937's follow-up) go on the Fixes page when their PR merges.
