# 2026-11-15: the still-asm header-inline copies, against the seven count-fragile functions (solo95)

**Done:** listed the game's still-asm functions on 97f43e295 (132 left with a `.asm` in asm/text and no matched row,
static initialisers and funclets aside) and took those that are copies of header inlines with a name for them. Each one's
header body was measured with `il-dump.py --function` on the seven count-fragile functions (518500, 51a740, 51b120,
5bd830, 52fe10, 49b6a0, 5f8180), and with `try-func.py` on each at shift 0. **One landed:** 6d0a80
`CVehicle::GetBodyDirtLevelUInt8`. Vehicle.h already had its body, without the `& 0xF` that the copy (and libGTASA's
inlined range in `CVehicle::Render`, which ends after the `and`) has; with it, and `Render` calling the getter as
Android's text does, the copy and `Render` match and no fragile function's symbol numbers move.

| address | copy | header | emitting unit | Android's header | symbols ahead of the pins | flips at shift 0 |
|---|---|---|---|---|---|---|
| 6d0a80 | `CVehicle::GetBodyDirtLevelUInt8` (`& 0xF` added) | Vehicle.h | Vehicle.cpp | body (no `& 0xF`) | 0 | none: **landed** |
| 61c170 | `CWeaponInfo::GetAnim2FireTime` (`m_anim2FireTime`, +0x54) | WeaponInfo.h | TaskAttack.cpp | declared only | +3 (all five units) | 518500, 51a740, 5bd830, 5f8180 |
| 685720 | `CWeaponInfo::GetStealthAnimGroup` (`m_animGroup`) | WeaponInfo.h | TaskPlayer.cpp | body | +3 | 518500, 51a740, 5bd830, 5f8180 |
| 61c1e0 | `CTaskSimpleFight::GetBaseAttackRange` (`m_aComboData[0].fGroupRange`, c170d4) | TaskAttack.h | TaskAttack.cpp | declared only | +2 (Camera, Init_overlay, PedGroup) | 5bd830, 5f8180 |
| 5329f0 | `CWorld::GetMovingEntityPtrList` | World.h | Entity.cpp | declared only | +2 (+1 for a CWorld member or two) | 5bd830, 5f8180 |
| 6672f0 | `CVector2D::operator=(const CVector &)` | Vector2D.h | TaskGoTo.cpp | body | +4 (all five, ControllerConfig too) | 518500, 51a740, 5bd830, 5f8180 |
| 6d56a0 | `CVehicle::DoReverseLightEffect` (empty, `ret 18h`; an out-of-line function, Android's order) | Vehicle.h (declaration) | Vehicle.cpp | declared, empty body in Vehicle.cpp | +7 (1 + 6 parameters; unnamed parameters cost the same) | 518500, 51a740, 5bd830, 5f8180 |
| 4a1340, 4a1360 | `CMaths::SinTabel` / `CosTabel` in radians | Maths.h | fxEmitter.cpp | body (radians) | 0 | none, but `RotateVecAboutVec` (4a1780) |

Left to others or out of scope: the 13 copies #2498 dropped (40ef90, 411580, 4a1390, 4a13a0, 54e8c0, 54e8d0, 5531a0,
5531b0, 59f040, 447010, 5dab80, 5dab90, 6a0590) are zsrv's (copies13, claimed 2026-11-14 23:45); 685720's unit is
TaskPlayer.cpp (zyqvolt's), so it was measured only; 421120, 509860-509890, 5b2ab0 and 5feba0 have only drafts as users;
the copies with a body and no name (#2498's list), the static initialisers and the PC-only osw.cpp/Pad.cpp/MemoryMgr.cpp
stubs weren't touched.

**Windows** (uniform shifts, `try-func --flags /FI<N declarations>`, shift N + 1, serial): near 0 they are the same on
97f43e295 and with 6d0a80 in: 518500 matches at 0 and 2 (not 1), and down to -35; 51a740 at 0-2 and down to -10; 51b120
0-16 and down to -26; 5bd830 at 0 and 16-62 (so neither +1 nor -1); 52fe10 0-2 and 4, and down to -9; 49b6a0 0-61
(not -1 or -2); 5f8180 at 0 only. Full serial maps of the final tree are in the PR. Parallel sweeps (several `try-func`
at once) gave a few different answers for 5bd830 and 49b6a0, so these maps are serial. So no header symbol ahead of PedGroup.cpp's
`CTaskComplexSequence` constructor or Init_overlay.cpp's handling literals can land: every body above adds 2 or more
there. No two of them cancel (all the deltas are positive and sum to 21 at most, where 5f8180 needs 64).

**Learned:** docs/symptoms/2026-11-15-0106-*: a header edit that moves no listed symbol can still move a window's edge.
The `& 0xF` alone moved 518500's lower edge (12 to 13) and 51a740's (24 matches now); two comment lines above the getter
did the same, and both together made 51a740 fail at shift 1. So the note on the body is in Vehicle.cpp, by `Render`.

SinTabel/CosTabel: Android's radians bodies with `(Int32)(Arg * SIN_TABLE_SIZE / TWOPI) & 0xff` (and `+ SIN_TABLE_SIZE /
4` for the cosine) match both copies (Android's `(UInt8)(UInt32)` gives `movzx` where the copies have `and eax, 0FFh`),
and with fxEmitter.cpp's and WaterLevel.cpp's callers passing radians as Android's do, WaterLevel.cpp matches and
fxEmitter.cpp's `RotateVecAboutVec` is 13 bytes off: three products `t * axis->x * axis->y` come out `y * x * t`. The
logging compiler has C2's temporary for `axis + 4` as `tv239` where the old form has `tv240`: one IL node fewer, so its
pointer hash (mod 4) puts it first. `(UInt32)`, `% SIN_TABLE_SIZE` and the bracketed constant don't change the count.
sprite2d.cpp's `DrawCircleAtNearClip` wasn't moved to radians. Left in asm.

**Decided:** only 6d0a80 lands. No pads, no declarations placed for the count.

**Next:** the blocked copies need 5f8180's and 5bd830's pins to have room first (both match at one count upward). The
sine copies need one more IL node in `RotateVecAboutVec`'s two inlines together (an odd number), from a natural form.
