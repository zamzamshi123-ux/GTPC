# 2026-11-30: #3736 (nrm) the compact and normal exes replace the patched one

**Asked (the user, 2026-11-30):** "can we go with compact exe and normal exe builds? compact exe must apply the securom
changes, normal exe shouldn't". The choice was **no SecuROM at all in Normal, and drop the patched exe**. Refined the
same day: Compact has one configuration, the SecuROM-matching build. Normal has a matching configuration held to a
sha256 of its own, so that nothing changes it unseen, and an x32 one, which is today's NonMatching. x64 comes later
and is only a placeholder (#4421).

## What the build makes now

There's one link, ld's (or LINK's with `--link7`), and `postlink.py`'s passes make two exes of it:

| Exe | Path | SecuROM pass | Held to |
|-|-|-|-|
| Compact (the default) | `build/gta_sa.exe`, and the same file as `build/gta_sa_original.exe` for the tools that read it | all 204 dual and equivalent functions | `config/gta_sa.sha256` (23343eaa…), unchanged |
| Normal | `build/gta_sa_normal.exe` | none, and nothing from asm/securom/ | `config/gta_sa_normal.sha256` (e995938f…, new), and the compact exe outside the pass's 204 slots (`postlink.check_normal`) |

`build.py --compact` makes Compact alone (it replaces `--original`). `build.py --normal-sha256` writes Normal's sha256,
and only does so if Normal's check against Compact passes. It's needed after a dual or equivalent function's code
changes.

Compact is the default and `build/gta_sa.exe` because it's what the project proves: the game's own exe, byte for byte.
Normal is defined by our cl 13 output, so its sha256 only pins it. What vouches for it is the slot check:

- **Normal's slots** are cl's code, padded with ld's fill. That fill is the script's `90` for these slots, which is
  what the compact link already gives them before the pass. So Normal needs no fill table, and no link of its own.
- **Measured on 00c24c5bc:** the two exes are the same length. 13,834 bytes differ, all inside the 204 slots, and
  nothing else does. A byte flipped outside a slot (4012e9, MD5Transform) is named and fails.
- **Against the old patched exe** (8bb916a8…), Normal differs only in the 10 equivalent functions' slots (603 bytes:
  45cea0 335, 4600f0 242, the rest 1-8 each). The patched exe had put those through the pass. Its 194 dual slots
  are Normal's byte for byte, which confirms that the fill is the one the patch used.
- **No reference into the middle of a slot.** Nothing outside a slot points into one: the config/labels/ rows inside
  the 204 slots (981) are named by no asm file. The pass already refuses jump tables. make-patch.py's relocation check
  had refused none of the 194.

## What went

- **Removed:** `config/gta_sa_patched.sha256`, `config/dual-patch.csv` and `tools/make-patch.py`. Nothing else
  needed them: `dual.py` and `try-func.py --dual` read the dual rows of config/matched/, not the patch.
- **build.py:** `read_patch`, `stale_patch`, `apply_patch`, `patched_original` and the second link are gone.
- **securom.py:** `not_patched` is gone.
- **try-func.py --dual:** no longer runs make-patch.py.
- **verify-cache.py:** no longer reads the patch.
- **ci-pr-files.py:** takes config/gta_sa_normal.sha256 from a pull request, checked to be a sha256, in place of the
  patch and its sha256.

## IDE

Every solution now has the configurations **Compact** (`build.py --compact`, `build\gta_sa.exe`), **NormalMatching**
(`build.py`, `build\gta_sa_normal.exe`) and **NormalX32** (what NonMatching was).

VS.NET 2002 adds **CompactLink7** and **NormalMatchingLink7**, which replace MatchingLink7. Their post-build steps are
`link7.py --matching --only-passes`, with `--compact` for CompactLink7. game's and renderware's own configurations
stay Matching and NonMatching, since both matching configurations compile src/ the same way.

## LINK 7.0

`link7.py --matching [--compact]` makes `build/link7/gta_sa_original.exe` and `build/link7/gta_sa_normal.exe`, each
checked as build.py checks them. Today LINK's compact exe has 10,500 bytes off, and the pass refuses 8 functions.
LINK's normal exe passes the slot check against that compact exe, in 196 slots, but isn't the pinned sha256.

Notes for #4308 (the switch):
- Regenerate ide/: CompactLink7 and NormalMatchingLink7 become Compact and NormalMatching. gen-ide.py reads
  `LINK7_BY_DEFAULT`, as before.
- Its gate list drops "`build/gta_sa.exe` equals config/gta_sa_patched.sha256".
- LINK pads a slot after cl's code its own way, not with ld's `90`, so Normal's sha256 may change at the flip. Run
  `build.py --normal-sha256` once the slot check passes on LINK's link, and commit that sha256.
