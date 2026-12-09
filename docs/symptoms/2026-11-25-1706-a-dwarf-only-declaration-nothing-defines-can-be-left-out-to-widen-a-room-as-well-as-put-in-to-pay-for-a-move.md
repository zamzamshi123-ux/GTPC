# A DWARF-only declaration nothing defines can be left out to widen a room, as well as put in to pay for a move

Family: tools

**Symptom:** a fragile unit's room is one-sided or empty, but no move is waiting to be paid for. The count payments
already in its headers were put there earlier for some other unit or move. They are declarations libGTASA's DWARF has
and nothing defines
([11-19-2311](2026-11-19-2311-a-count-payment-is-a-declaration-libgtasas-dwarf-has-and-no-libgtasa-unit-defines.md)).
On main 2f180b294, Stats 55a780 had -1..+0 and ControllerConfig 52fe10 had -10..+1.

**Try:** take some of them out again. Both directions are backed: the original declared them, and nothing in either
binary depends on them. ordy's #4106 and the maintainer's #4122 left such declarations out to pay for a backed move.
wid (#4144, 2026-11-25) left out seven only to widen rooms, and the maintainer merged it:

- font.h: `GetMaximumWidth(float, float, char *)` (-4) and `GetTokenColour(char *)` (-2), which pay2's #3528 and pay's
  #3506 had added as payments (comments at font.h:158-159 and 171-172);
- FileLoader.h: `LoadMapZones` (-2), `LoadBBFromCollisionFile` (-4), `LoadMLOInstance` (-3), `LoadMultiBuilding` and
  `ReloadObject` (-4 together), from dod3's #3883 combination, which was also chosen for the count
  (FileLoader.h:107-108, 125-126, 143-144 and 163-164).

Each place keeps a comment naming what libGTASA declares there (libGTASA's font.h:278 and 294, FileLoader.h:140, 155,
175, 192 and 194) and why it's out. aud61's audit (no PR) confirmed that none is referenced in src/, asm/ or config/,
that libGTASA's `nm` has no definition and each name has exactly two declaration DIEs, and that no PC function is one
of them under another name.

Choose by who reads the header (wid's `k/readers.py`): font.h reaches only Stats (after its key split),
ControllerConfig and Init_overlay. FileLoader.h reaches only Stats (before its split), Init_overlay, SurfaceTable and
shopping. Leave out one that a third unit's room needs. `LoadCollisionFromDatFile` (FileLoader.h:111) stayed, as
without it Init_overlay would have had only -2 of room. Rooms after #4144: Stats -5..+3, ControllerConfig -4..+7,
Init_overlay -4..+32, shopping -11..+32 and SurfaceTable -31..+29, the rest unchanged
([11-24-1647 (rooms)](2026-11-24-1647-after-4095-four-fragile-units-have-no-upward-room-and-camera-has-two-symbols-downward-so-a-change-to-a-shared-header-has-to-be-measured-on-every-unit.md)).
For units whose keys sit in two groups, see
[11-25-1706 (2-D)](2026-11-25-1706-a-unit-whose-keys-sit-in-two-groups-has-a-two-dimensional-count-map-so-sweep-a-shift-of-the-later-group-alone-before-calling-it-out-of-room.md).

wid's removal pool (`~/.cache/gtasa-pc/fm/wid/undecl.txt`, with each one's readers in `undecl-readers.txt`) has 360
header declarations whose name appears nowhere else in src/, isn't in functions.csv and isn't defined by Android's
decompilation. Check each against libGTASA before using it. The names in `dw-defined.txt` (18) have libGTASA bodies,
so they aren't DWARF-only, and a declaration that neither Android nor the DWARF has is the unbacked kind cam3 removed
(#3832), which needs its own check.

A removal is backed but does nothing except count. Say in the PR that it reverses an earlier payment, as wid did.

cs2 (#4149) then used the same kind of removal as a negative payment, not to widen a room: five more
(`CQuaternion::Add` and `Subtract`, `CVector::FromUnitCross`, `CStreaming::GetMemoryUsed`,
`CCutsceneMgr::DisableCutsceneShadows`, -11 in all) paid a home move of CLightFxs into specialfx.h (+13), which in turn
paid #4061's last fix
([11-25-1845 (PCH payment)](2026-11-25-1845-a-backed-precompiled-header-payment-is-a-home-move-into-it-of-something-pc-has-paid-down-with-declarations-nothing-defines.md)).
aud63 (#4151) checked that docs/decompiling.md's negative payments (:3163, rmd) allow it and that none of the five had
been added as a count payment. Its pool of what's left in the precompiled header is in that file.

**Issues:** none closed. It enables #3750's and #4061's header work. Camera's gHCM got no room from it.
