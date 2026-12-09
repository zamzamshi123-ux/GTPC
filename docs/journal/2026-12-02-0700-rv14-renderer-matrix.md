# 2026-12-02: the renderer matrix, finished (rv14, #4689, PR #4732)

I picked up rv9's paused draft. I merged main twice; there was no force-push. Main had rewritten `side-by-side.py`
and `scene-hook.patch` (lx43's fx and underwater scenes and intro-cutscene wait, win1's Windows switches), so I took
main's versions and put the matrix back on top. Main already had the area, menu and underwater pieces. The clang exe
now uses the hook's `$GTASA_SCENE_RENDERER`, `NODIALOG` and `NOINTRO` instead of a registry value and Return pokes.
What was still missing: the hook's frame rate in "ready" (and the frame limiter off), the port's GPU runs, the
Vulkan shader logs, and `matrix` itself, with the -O2 exe as `clang-o2-*` once #4731 merged. I ran all 28 scenes
with the 12 labels. The results and the table are in docs/linux-port.md, "Every build and renderer against D3D9".
I removed rv9's docs/renderers.md, since its content is there now.

**Found:** the radar is missing on Vulkan with lavapipe (from the -O0 clang exe and the port), but the -O2 exe and
RADV draw it (#4791). The port on the RX 5700 XT is about 2 levels brighter than on llvmpipe (#4792). Before #4787,
the clang exe's Vulkan skipped the env-map and dual-pass vertex shaders' draws (8 flag sets). #4787's table covers
them.

**Learned:**
- Each wine run copies the 544 MB prefix template. Two at once under /tmp come to about 1.6 GB, so I put the second
  stream's `--work` on disk (the worktree's build/).
- One wine stream plus one port stream ran at about 1 and 2.3 minutes a scene. The loading-screen stall hit about
  one wine run in ten, and up to three in a row for one scene (car-close), at load 30.
- `pkill -f "<pattern>"` in a shell whose own command line has the pattern kills that shell, as `pgrep -f` matches
  it: wait on a PID with `kill -0` instead.
- The rain, the water ripple and the grain are random or phase-dependent, so their scenes can't measure a renderer.
  Even the two D3D9 builds differ there by up to 8.
