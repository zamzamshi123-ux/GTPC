# find -L or grep -R on deps/ follows Wine's z: drive to the whole filesystem, so search each SDK directly and never deps/wine

Family: tools

**Symptom:** a search of deps/ for an SDK definition doesn't end, and lists files from all over the machine, other
projects included. dat (2026-11-27) ran `find -L deps` while looking for a header that defines GUID_NULL, and it
started listing other GTA decompilations' file names, which CONTRIBUTING's Sources rule puts off limits. dat stopped it
at once and opened nothing.

**Try:** know what's under deps/ before searching it. `deps/wine` is the Wine prefix the build uses (tools/vc7.py sets
`WINEPREFIX` to it), and like every Wine prefix its `dosdevices/z:` is a link to `/`. In a worktree, the other entries
of deps/ are links to the main checkout's (each SDK, the game, the compilers). So:

- don't follow links across deps/ as a whole: `find -L deps`, `grep -R ... deps` and `rg -L ... deps` all walk into
  `dosdevices/z:` and from there the whole filesystem;
- never search under deps/wine at all;
- name the SDK you mean, with a trailing slash so a worktree's link is followed once: `grep -rn GUID_NULL
  deps/dx90bsdk/ deps/wmfsdk9/ deps/vc7/`, or `find -H deps/dx90bsdk ...`, which follows only the link on its command
  line. Plain `grep -r` doesn't follow links below its arguments, so it's safe on an SDK's own tree.
