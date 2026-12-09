# 2026-11-30: (bspd) build.py's link step about 6× faster, same linker script

**Asked (the user, 2026-11-30):** how to cut build time. With every object cached, a no-change build still took 74-93 s,
and cProfile put nearly all of it in Python in `link_with_ld`, not in ld or wine.

## Done

A pure refactor of `tools/build.py`, nothing it writes changes:

- `script_lines`: for each file that starts a library slot it built `later` from every file after it in the section and
  scanned it (quadratic, about 48 s), calling `library_slot` on each. Now the section's addresses and whether a slot
  covers each are worked out once, and `slot_ends` gives "the next file no slot covers, else the next file" by index,
  back to front (files are in address order; for an order that isn't, it scans as before).
- `library_slot` takes the sorted slot starts (`starts=`) instead of sorting `slots` on each of its 1.28 million calls
  (about 43 s); `script_lines` and `asm_files` pass them. Its other callers (report.py) are unchanged.
- `ready_object` takes `contested` (contested_aliases) and `aliased` (the names config/aliases/ has) from
  `link_with_ld`, worked out once per link instead of once per object (473 objects).
- `link_with_ld`: the placed rows grouped by source once, and MATCHED read once for the data-only units, instead of per
  source.

## Measured (24 cores, this worktree, own object cache)

| | before | after |
|---|---|---|
| cold (empty cache, no build/) | 164.7 s | 117.0 s |
| cached (full cache, no build/) | 85.1 s | 25.6 s |
| no-change build.py | 73.3-74.3 s | 12.6-12.9 s |
| --nonmatching | 79.3 s | 11.6 s |
| --nonmatching --link-only | 75.0 s | 11.2 s |
| --link7 | 93.2 s | 32.5 s |
| --nonmatching --link7 | 13.3 s | 13.6 s |
| check-relocation.py | 88.7 s | 28.4 s |
| count-windows.py --shifts -2:2 | 139.1 s | 130.8 s |
| try-func.py --all | 37.6 s | 33.6 s |
| link7.py --nonmatching --check | 18.7 s | 20.2 s |

count-windows is its 70 compiles under wine (`select.poll` is all of its profile), and try-func and link7 --check don't
go through `script_lines`, so they barely move.

**Same output:** build/gta_sa.ld, gta_sa.rsp and build/obj/gta_sa.map are byte for byte the same before and after
for the matching build, `--nonmatching`, `--link7` and `--nonmatching --link7`; so are every exe's sha256 and
check-relocation's gta_sa_moved.exe, and the gate tools print the same (but the order of ml's lines under threads).

## Next

What's left of a no-change build (about 13 s): ld and wine, `ready_object`'s COFF work (about 4 s across threads) and
the inputs digests (about 5 s). count-windows could share compiles between shifts, which is a separate change.
