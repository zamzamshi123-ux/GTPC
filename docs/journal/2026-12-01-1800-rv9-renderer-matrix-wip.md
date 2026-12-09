# 2026-12-01: renderer matrix, WIP (rv9, #4689, #4728)

Paused at the user's change of priority (the Linux port first). `side-by-side.py matrix`, the hook's area, menu and
frame rate, two new scenes, and the first results (finished by rv14: docs/linux-port.md, "Every build and renderer against D3D9").

**Learned:** the clang exe's GL/Vulkan frames under wine carry PC's gamma ramp (RWMBR's swap) and wined3d's D3D9 frames
don't (Xvfb ignores the X ramp): compare them with `--ramp-a 256`. The port's nix shell with `withXvfb` links the
x86-64 libglvnd; build without it. playtest.py's intro skip can't find the clang exe's main loop.
