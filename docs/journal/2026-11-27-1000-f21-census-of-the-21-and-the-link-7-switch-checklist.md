# 2026-11-27: #3750/#3736 (f21) census of the 21, two placed, and what the LINK 7.0 switch needs

**Asked (maintainer, 2026-11-27):** the IDE builds' Matching configuration linked by LINK 7.0, i.e.
`LINK7_BY_DEFAULT = True`. Census the 21 own functions `link7.py --compare` puts out of place, land what an allowed
change places, say exactly what each of the rest would need, and prepare (not make) the switch.

**Answer:**
- **21 → 18** own functions out of place (14 → 12 objects), by two config pull requests, both merged: #4237 names
  text.cpp's four byte-identical twins in cl's emission order (2), and #4236 makes the empty sub_452F90
  pedpath.cpp's first definition (1). Their journals are 2026-11-27-0920-f21-* and -0930-f21-*. LINK's `.text` bytes
  in place go from 89.83% to 90.26%.
- **None of the other 18 has an allowed lever.** Six wait on the precompiled header, ten are the original's own holds
  with no text that gives them, and two are the maintainer's calls (below).
- **#3750 at 0 wouldn't be the switch.** LINK lays out each object's inline copies in cl's order too, and about 1,050
  of those are out of place (l7r, cpo). `build.py --link7` on this tree runs cleanly and doesn't match (477,296 bytes
  differ). Linked with the order emulated (each object's section table in config's order, `--emulate-order`), both
  exes match today.

**Baseline:** origin/main 2a48fd971 (21 of 11736 in 14 of 473), then the same tree with #4236 and #4237 (= main
cd72e873c): build.py `matches` (23343eaae1b8ec10), 18 of 11736 in 12 objects.

## The 18

ord8's census.py gives the same 18 in the same 12 objects as link7.py. The causes are from cen2, hlb, w7, wnt, uk3 and
l7r (#3750, #3736), each re-read against the tree; none changed.

| unit | function (original's address) | kind | what it would need |
|-|-|-|-|
| AnimManager.cpp | GetAnimation 4d39f0 | P (GetHashKey) | 1,344 B more of the unit's own IL ahead, or another `.pch` content/order (pch5) |
| Timer.cpp | UpdateVariables 5618d0 | P (CMaths::Min) | 7,106 B; Timer.cpp's `.bss` breaks without the `.pch` (pchx) |
| font.cpp | PrintChar 718a10 | P (`??0CRect`) | 19,864 B; `/Yu` proven by `.bss` |
| loadingscreen.cpp | RenderSplash 58ff60, StartFading 590530 | P (`??0CRect`, 15,863 B short); StartFading only behind it (hlb) | pco's m3 `.pch` order frees it, but moves AEPoliceScanner's count-fragile 4e7158 |
| fxSystem.cpp | `~FxSystem_c` 4aa260 | P (`~CAEFireAudioEntity` on `??1CAEAudioEntity`, `.pch` 0xae50) | a window of about 24 bytes of unit IL (hlb) |
| replay.cpp | RestorePlayerInfoVariables, RestoreStuffFromMem, FinishPlayback, TriggerPlayback, PlayReplayFromHD | the original's hold: first users of `??4CPlayerInfo` / `??4CPlayerPedData` that were never emitted (hlb, w7) | no readable form places a first user there |
| AEWeatherAudioEntity.cpp | AddAudioEvent 506800 | the original's hold: ours holds UpdateParameters (Placeable's P closure, `??0CColPoint`, Magnitude), the original has it ahead of AddAudioEvent, so AddAudioEvent was held too, by nothing ours has (hlb) | none: 4 functions, AddAudioEvent is last in both orders |
| TaskAnims.cpp | `~CTaskComplexPlayHandSignalAnim` 61bdf0 | the original's hold, one pass late, `??_G` one more (hlb) | none: `.pch` gap, a later static and libGTASA's class place ruled out |
| AECollisionAudioEntity.cpp | ReportWaterSplash(CPhysical*) 4dae40 | Magnitude's R2 record; the original held it too (its `.rdata` literal order; DWARF call_line 532) | libGTASA's order plus a hold on PlayBulletHitCollisionSound that nothing gives (uk3) |
| StencilShadows.cpp | GetStencilShadowDistSq 711160, ...DistSq2 7111f0 | Magnitude's R2 record (binding) and TransformIntoWorldSpace's `.pch` gap | Init, Shutdown and RenderStencilShadows held in the original: three holds, no text (uk3) |
| Wanted.cpp | WorkOutPolicePresence 5625f0 | libGTASA's order places it only if ClearWantedLevelAndGoOnParole, IsClosestCop and ComputePursuitCopToDisplace wait a pass (w7) | **maintainer:** wnt's fitted order plus an unbacked `#include "Placeable.h"` gives 1 → 0 (zsrv's `fm/wnt/Wanted.e2.cpp`) |
| PlayerPed.cpp | nullsub_409 60b640 | an empty function in pass 2 (between LOSBlockedBetweenPeds and Compute3rdPersonMouseTarget) | **maintainer:** only a dead call holds it (h0: `LOSBlockedBetweenPeds(NULL, NULL)` gives 0 of 68), #4216's K question |

For nullsub_409, f21 checked two more things. Nothing in the exe refers to 60b640: there's no pointer to it, and no
`call` or `jmp` rel32 in `.text`. libGTASA has six PlayerPed.cpp functions that PC lacks between
LOSBlockedBetweenPeds (:2400) and Compute3rdPersonMouseTarget (:3584): FindSprayableBuilding :2452,
DisplayTargettingDebug :2671, RotatePlayerToTrackTarget :2807, GetTouchDistance :3073, HandleTapToTarget :3111 and
HandleMeleeTargeting :3383. Pass 2's definition order allows any of them. DisplayTargettingDebug, a debug display,
is the natural empty one, but naming it so would be a guess, and a name doesn't hold it.

Boundary check: of the 18, only AEWeather's AddAudioEvent is at the end of its unit's address range. It's a
CAEWeatherAudioEntity member, so it can't be another file's the way sub_452F90 was.

## The switch

Measured on the tree with both pull requests (main cd72e873c), as `build.py --link7` and the IDE run them:

| step | result |
|-|-|
| `build.py --link-only --link7` | runs (1m52s), exit 1: `doesn't match`, 477,296 bytes differ (first 403d60, Building.obj's copies); patched sha 91936b4d…; the SecuROM pass refuses 65 of 204 functions in the compact exe (their bytes call moved code) |
| `build.py --nonmatching --link7` | `built build/link7/gta_sa_nonmatching.exe`, exit 0 |
| `link7.link(True, reference=link7.script_reference())` + `check_matching()` (scratch `emu.py`: build.py's link with `--emulate-order`) | **both exes match**: original 23343eaa…, patched 8bb916a8… |
| `ide.py link Matching --compiled DIR` + `ide.py postlink Matching --compiled DIR` (ide/vs2002's MatchingLink7 steps, with build.py's 473 objects copied into DIR) | link exit 0; postlink exit 1 with 11 `error GTASA` lines, the same image as `build.py --link7` (patched sha 91936b4d…) |
| try-func.py after the failed LINK build | runs (it doesn't read build/doesnt-match); data-coverage.py refuses (`run build.py first`), as after any build that doesn't match |

So the tools run end to end. What's missing is the objects' order: about 1,050 copies and the 18 own functions.

**The flip pull request, whichever route:**
1. tools/build.py: `LINK7_BY_DEFAULT = True`.
2. `python3 tools/gen-ide.py`, and commit ide/vs2002: MatchingLink7 becomes Matching, and build.py's Matching goes.
   The NMake projects don't change: ide.py reads the constant, so NonMatching becomes `build.py --nonmatching` alone,
   with no GNU ld check.
3. .github/workflows/report.yml: remove the two `continue-on-error` LINK steps (lines 68-77). The `build.py` and
   `build.py --nonmatching --link-only` steps are LINK's then. verify.yml stays.
4. The `link7.py --nonmatching --check` gate compares with **ld's** build/gta_sa_nonmatching.exe. After the flip,
   `build.py --nonmatching --link-only` doesn't write that file, so the gate would read a stale exe or refuse. Either
   drop it, or run it after `build.py --nonmatching --ld --link-only`. Say which in CONTRIBUTING.md,
   docs/workflow.md, .claude/skills/match-chunk/SKILL.md and the agents' brief.
5. Docs that name the default: CONTRIBUTING.md, docs/workflow.md, docs/decompiling.md ("Linking with LINK 7.0"),
   ROADMAP.md Phase 2 (steps 1 and 8), ide/README.md (the configuration table and its "until the switch" lines).
6. Keep binutils in nix/ci-shell.nix and keep `--ld`: check-relocation.py's moved link and securom.py's and
   make-patch.py's trial links go through `link_with_ld`, which `LINK7` doesn't change.

**The two routes (the maintainer's decision):**
- **Sources.** Wait for the 18 and the roughly 1,050 copies. cpo's census: 270 template first-use order, 312
  implicit members and vtable-emitted virtuals, 268 include order, 447 holds, 30 left of in-header order. Most have no
  backed lever yet. cp2 (zsrv) has the include-order and `.cpp`-order classes.
- **Tools, now.** build.py's `link_with_link7` passes `emulate=True` to `link7.link`, which reorders each cl object's
  section table by config's addresses: the same layout knowledge ld's script uses today. Measured above: both exes
  match. It also needs:
  - `link7.py --matching` to accept it (it refuses `--emulate-*` today);
  - `raw_object`'s `--compiled` branch to permute an IDE's objects too. Today it returns `compiled[stem]` before the
    emulation, so the IDE's Matching wouldn't match without that;
  - the docs to say the order is still emulated, so #3750 stays open as a source goal.

**Not needed for the flip:** check-relocation.py (ld's moved link), data-coverage.py and the map readers. sw showed
they read the same build/obj/gta_sa.map after either link.

## Scratch

`~/.cache/gtasa-maintainer/f21/`: journal.md, gates.sh, emu.py.
