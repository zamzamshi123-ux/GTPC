# ArrestCamOne follows TheCamera, which ties Camera.h's count to the other units' windows

Family: locals

**Symptom:** a declaration in Ped.h, WeaponInfo.h or Camera.h breaks a Camera.cpp function, and build.py's file offsets
name 519810, 52f110 or 55a210. Those are file offsets, not addresses: .text's raw data starts at 0x400, so the address is
the offset + 0x400c00 (11-14-0544). dec8's three (17-0148) were 51a740 (`Process_DW_HeliChaseCam`), 52fe10 (ControllerConfig's
literal-heavy one) and 55a780 (`ConstructStatLine`). 519810 (`Process_Cam_TwoPlayer_InCarAndShooting`) matched at every
uniform `/FI` shift, `TheCamera` at all 64 buckets.

**What it is** (try-func on the whole unit, `/FI` shifts, il-dump, logging compiler, on a2897472a): `ProcessArrestCamOne`
(518500) lets `TheCamera` (7234, bucket 2) go after the constant 1110704128 in bucket 0 and before 5000 and 8 in bucket 8.
With `TheCamera` at 59-63 it's let go after `"BUSTED"` (B) and `TheText` (T) instead, and 518500 fails for every B tried
(T 51-55, B 45-62). It matched at 0 and 2. `TheCamera` is declared in Camera.h after CCam, ahead of every header
Camera.cpp includes after it, so a CCam declaration moves it as it moves T, B, `gHCM` (H) and `gHandShaker` (S). A
Ped.h or WeaponInfo.h declaration moves T, B, H and S but not `TheCamera`.

Uniform `/FI` windows on a2897472a, shift 0 being the tree:

| Unit | Matches at shifts |
|---|---|
| Camera.cpp | 62, 63, 0, 1 (51a740 fails at 2-32 and 48-51, 518500 at 9, 11-15, 17-60, 51b120 at 24-44, 51b850 at 21-23, 25-47) |
| ControllerConfig.cpp (52fe10) | 0-2, 7-8, 13-15, 19-35, 37, 40, 42, 44, 46, 48, 50, 52, 54-63 |
| Stats.cpp (55a780) | 0-2, 4-5, 7, 9-10, 13-15, 17, 23-24, 31-34, 38-40, 42, 44-47, 50, 53-54, 56-58, 61-63 |
| PedGroup.cpp (5f8180) | 62, 63, 0-3 |

The tight ones are ControllerConfig and Stats at 61..2 and PedGroup at 62..3. Costs: CPed's `nullsub_367` member 2;
`CWeaponInfo::IsThrowWeapon`'s in-class body 3 (2 on 2be6020b1, which has its declaration); a CCam member with n parameters n + 1 (15 placeholders and `ProcessBetaForCar`'s stub,
all sixteen, 66). With all three changes, P being Camera.h's share, the other units need P + 5 in 61..2 mod 64 and
518500 needs `TheCamera` (2 + P) out of 59..63. Both can't hold: `TheCamera` would be at the shift less 3. So
something that moves T and B but not `TheCamera` has to come in Camera.cpp.

**Where it went:** with P = 59 (every stub a member but 50e330, which keeps its free form, and 50e3c0 as
`ProcessBetaForCar`; `TheCamera` 61) and the other units at 0:

- `CHeliCamSettings` and `gHCM` where the DWARF has them (Camera.cpp:17533, 17637: after the DW cinema cameras' globals,
  ahead of `WaveFunc`), not ahead of every function: H 18 -> 12 and B 47 -> 58, as gHCM is now below 518500.
- `PLAYERFIGHT_TREND_SMOOTHING_CONST` and Android's `TiltTopSpeed`, `TiltSpeedStep` and `TiltOverShoot` in the top block,
  in Android's order: unused on PC, and its data has them, with Android's values, between `PLAYERFIGHT_LEVEL_SMOOTHING_CONST`
  (8cc39c) and `ZOOM_ONE_DISTANCE` (8cc3e0). B +4 and H +4: B 62, H 16, T 53, S 39.

A pad between the top block and 518500 at that state (B alone with H, `TheCamera` 61) matched at +3, +4 and +6 and failed
at +1, +2, +5, +7, +10, +20 and +30. The HELI_CAM_* constants in the top block as well (FAKEMATCH #2103) give H 30, out
of 51a740's 7-19.

**Try:** when a Camera.h change and a later header's change both have to land, read 518500's `TheCamera` first: it's the
one pin a later header doesn't move, and a Camera.cpp move of T or B (the original's declaration order) can pay for what's
left.

Re-measured on 2be6020b1 with all of it landed (uniform `/FI` shifts, 0 the tree): Camera.cpp 0, 2, 3, 48-50, 55-63;
ControllerConfig 54-63, 0-2 and others; Stats 61-63, 0-2 and others; PedGroup 62, 63, 0-3. Joint room: -2, -1, 0, +2.
