# 2026-11-28: #3751 (wp1) the second, empty precompiled header for sixteen units

**Asked (user, through the maintainer, 2026-11-28):** "Accept, listed with evidence". That's the second precompiled
header measured in docs/journal/2026-11-28-1925-wp1-*, as an extension of the no-PCH exception. Land it in the same
style as NO_PCH_UNITS: each unit with its evidence in a comment, the same setting in gen-ide.py and the committed ide/
files. Keep it minimal and explained for hand review.

**Answer:** landed. On main d0254d5ce:
- copies out of order (seq2) **317 → 292**;
- own functions out of place **10 → 9** (font's PrintChar comes in);
- `.text` in place 0x412f62 → **0x418322** (97.75% → 98.24%), objects at the original's address 801 → 811;
- LINK 7 image **114,782 → 90,516** bytes differ (patched **112,774 → 87,613**), -24,266;
- `.bss` the same in all 473 objects (bssdump.py), `.rdata` in place the same (0x47af3), `.data` 100%;
- every function's bytes the same, and every gate passes.
- after merging main 1f3636dfd (#4345, none of these units): copies **234**, own **9**, `.text` 0x418371 in place, and the
  image **89,953** bytes differ (patched **87,049**). `.bss` is the same, and every gate passes again.

## What changed

- **src/Game/precompiled_empty.h**, new: the second header. It holds only a comment saying what it is. Its name is
  ours.
- **tools/build.py:**
  - EMPTY_PCH_UNITS goes right after NO_PCH_UNITS. Its comment gives the ruling and the evidence, and each unit's line
    gives its copies out of order, main's `.pch` against the empty one.
  - Those units get `/FI` and `/Yu` of build/pch's copy of the header (empty_pch_flags). The header is made once per
    set of flags by `/Yc` of PCH_UNIT, as the C header is (make_c_pch).
  - Their cache keys carry the empty header's digest (empty_pch_digest) instead of precompiled.h's.
  - pch_text(source) gives the header text a unit compiles with.
- **tools/bss-order.py:** `--pch` writes pch_text(source), so these units are read under their own header.
- **tools/gen-ide.py and ide/:** these changes are generated.
  - VS.NET 2002 gets a third creator unit, ide/vs2002/precompiled_empty.cpp: `/Yc` with no name, with the header
    force-included, into `gtasa_empty.pch`.
  - Each of the 16 gets PrecompiledHeaderThrough and ForcedIncludeFiles of `Game/precompiled_empty.h;$(NoInherit)`,
    and that `.pch`.
  - The other projects list the new header.

## The evidence per unit

Each unit was compiled with main's `.pch` and with the empty one (pcho's `ev2.py`, d0254d5ce). The counts are copies
out of order in the unit (n - LIS against the original's addresses), and every own function's bytes and the `.bss`
order were compared:

| unit | copies | other |
|-|-|-|
| AnimBlendUpdate | 4 → 1 | |
| AEPedSpeechAudioEntity | 1 → 0 | count window 4e4840 |
| IplStore | 11 → 9 | |
| ColModel | 1 → 0 | |
| Collision | 4 → 3 | |
| carctrl | 17 → 13 | count windows 42f3c0, 430050 |
| script11 | 3 → 2 | |
| script4, script5 | 1 → 0 each | |
| FileLoader | 1 → 0 | |
| FileLoader_overlay | 2 → 0 | |
| Physical | 4 → 1 | |
| fluff | 1 → 0 | |
| font | 0 → 0 | own 1 → 0 (PrintChar); its `.bss` proves `/Yu` (pchm2) |
| TaskBasic | 2 → 0 | |
| WeaponInfo | 1 → 0 | |

Every unit has the same bytes and the same `.bss` order as with main's `.pch`. With no `/Yu` at all they'd lose it
(pchx: WeaponInfo 3 `.bss` symbols out, fluff 4, Physical 2, IplStore 6), so `/Yu` of something is what they were built
with.

**Frontend.cpp, pchx's 17th, isn't listed.** Its copies are 4 out of order either way on today's main (#4344 changed
its neighbours), and only their order among themselves changes. A unit goes in only with evidence, and it's WP3's
unit.

## Measured

- **seq2, `link7.py --compare` and the LINK 7 image:** as in the answer.
- **imgattr.py, by object:** most of the bytes are Physical's, font's, fluff's, IplStore's and TaskBasic's, as in the
  1925 entry.
- **Count rooms** (`count-windows.py --shifts -32:31`):

  | function | main | this change |
  |-|-|-|
  | carctrl 42f3c0 | -32..+31 | -32..+31 |
  | carctrl 430050 | -32..+5 | **-32..+3** |
  | AEPedSpeech 4e4840 | -17..+31 | **-32..+29** |

  All three match at 0. No other count-fragile unit is in the list, and no header changes, so no other window moves.
- **aud135's two bounds** (loadingscreen's RenderSplash 166 bytes clear of `??0CRect`, and AnimManager's
  GetAnimation(uint32) 1,918 clear of GetHashKey) aren't touched: neither unit is listed, and precompiled.h is as it
  was.

## Gates

All on the final tree:
- build.py `matches`, and the original's sha256 starts 23343eaae1b8ec10;
- the patched exe equals config/gta_sa_patched.sha256;
- `try-func.py --all`: 0 failed;
- `build.py --nonmatching --link-only`: built;
- check-relocation: only the usual _TEXT_HA and .rsrc values;
- `link7.py --nonmatching --check`, `gen-ide.py --check` and check-build-tools (0 problems) all exit 0.
