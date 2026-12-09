# 2026-11-11: CReplay::PlayBackThisFrameInterpolation as a draft, and a pad sweep of every draft

**Done.**

- replay.cpp (#50): `CReplay::PlayBackThisFrameInterpolation` (45f380, 3440 bytes) is written, reversed from the asm,
  as a draft. Its packet switch has the original's 20 cases in the original's order (the six vehicle packets that
  create a vehicle with placement `new` into its old pool slot when its model is loaded, the new ped, ped update,
  camera, clock, weather, time, bullet trace, camera shake, ped and vehicle deletions, clothes and frame-end packets,
  and the end of a buffer, which moves to the next buffer or finishes the playback). It's 0x5c bytes short of the
  original: see the comment on it.
- Every file with game drafts was compiled with `/DNONMATCHING` and 0 to 63 `struct` declarations ahead of the
  file, and compared against the original with relocations masked. Only `AllocateDefaultTasks` (#1604) changed with
  the count; five others (4c4220, 5d84c0, 70fa70, 692550, 6ce020) compare clean that way at every count, so what's
  left of them is outside what was compared (relocation targets, constants, funclets or jump tables).

**Learned.**

- `CMatrix::ScaleAll` scores weighted=111 in this function, 86 in `Extract` and `ProcessPedUpdate` and 76 in a small
  helper, against inlT=74, and the original inlines it only here. Written out as loops, it inlines, but the loops
  aren't the original's (a counter where it has an index, and the factor reloaded where it keeps it on the x87 stack).

**Next.** The ScaleAll inline, then the handle the placement `new`s save for their funclets.
