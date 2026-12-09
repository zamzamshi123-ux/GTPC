# 2026-12-01: script.cpp on a precompiled header of its own, Pad.h and Timer.h after color.h (#4475)

**Done:** script.obj's CPad::EnableControlsScript (4633a0) is in place. The original has it after CCamera::ForceCinemaCam
(463390, a copy of the unit's Camera.h) and ahead of CTimer's GetTimeElapsedInMillisecondsNonClipped and GetDebugTimer
(4633b0, 4633d0), followed by CEntity::GetIsStatic (4633e0). Ours came out where the unit reads Pad.h, late.

A precompiled inline's copy comes out where the unit's own IL passes the inline's offset in the `.pch`
(docs/symptoms/2026-11-25-1428-*). EnableControlsScript is the last record of Pad.h's 12.2 KB of IL. So with Pad.h
precompiled, it lands right ahead of whatever comes next in the list.

`cen12` put Pad.h at each of the 17 places in the short header's list and found no gain (#4475): ahead of Timer.h, CTimer's
copies move past GetIsStatic's. Moving Timer.h with Pad.h fixes that: with both right after color.h, EnableControlsScript is
at P 32469 and CTimer's at 33527-34381. The window is between ForceCinemaCam at U 27689 and GetIsStatic at U 41364.

- `src/Game/precompiled_script.h` is a precompiled header used by script.cpp alone (build.SCRIPT_PCH_UNITS, moved from
  SHORT_PCH_UNITS, under the user's 2026-12-01 go-ahead for measured `.pch`-list changes). It holds precompiled_short.h's
  18 headers with Pad.h and Timer.h right after color.h. The unit text doesn't change.
- tools/gen-ide.py has the header's through name and unit, and ide/ is regenerated.

The order came from a search (one-unit compiles), not from a known original list.
- Pad.h then Timer.h after color.h, Quaternion.h or TxdStore.h: 1.
- After matrix.h: 3. CRGBA's copies go after ForceCinemaCam.
- After AnimManager.h or later: 2. GetIsStatic goes out.

color.h has the widest margins (4,780 / 6,983).

**Left in script.obj:** EmptyScriptFunction3's row (4650e0, no form: `cen12`'s result).

Measured on main 8663869ed (with #4737):

| | main | this |
|-|-|-|
| build | `matches` 23343eaae1b8ec10 | `matches`, twice (normal exe too) |
| copies out of order (seq2/cen6) | 42 in 16 objects | **41** in 16 (script 2 -> 1) |
| own functions out of place | 0 | 0 |
| adjacent original pairs (pairreg) | | fixed 1, regressed 0 |
| `.text` in place (LINK 7) | 0x42a642 | 0x42a6d6 |
| objects at the original's address | 867/883 | 867/883 |
| LINK 7 image (`--link-only --link7`) | 4,109 bytes differ | **3,476** (-633) |
| strict | 19,962 exact, 0 SUSPECT | 19,980 exact, 0 SUSPECT |

Also: try-func --all 0 failed; `--nonmatching` builds; check-relocation and data-coverage (0x0 of 0xc3) as main's; no non-`.text` symbol moved (12,875); `.bss` 0 of 1,036 objects differ (bssdump); objcmp: only script.obj's sections differ, in order and in cl's numbered `$L`/`$T` EH labels (with those normalised, all 201 functions and every other section are byte-identical); cwprobe --full all -9..+14 at 0, every room as main's; `count-windows.py --shifts -2:2 --check` passes (script.cpp hosts no count-fragile function); `gen-ide.py --check` passes.
