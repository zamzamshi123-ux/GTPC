# 2026-12-02: carai's GetTimeElapsedInMilliseconds copy in place: libGTASA's order plus a tagged cast (#4475, #4823)

**Done:** Timer.h follows libGTASA's DWARF:
- GetTimeElapsedInMilliseconds (Timer.h:83) reads `ms_fTimeStep` and comes ahead of GetTimeStep. GetTimeStep moves to
  the DWARF's place, after GetTimeScale/SetTimeScale (:90).
- None of libGTASA's 90 inlined instances nests GetTimeStep.
- carai.obj's copies now come out as the original's: GetTimeElapsedInMilliseconds (41bd30) ahead of GetTimeStep
  (41bd50).
- Copies out of order (seq2) go 7 -> 6, with own 0. LINK 7's `.text` diff goes 0xce -> 0xa7 bytes.

**FAKEMATCH #4823: the explicit `(uint32)` cast.**
- This is zsrv's `op` rule T512 (#4475, 7331039275). ProcessPed (625270) orders its MagnitudeSqr by a count of its
  compiler temporaries, mod 512. Main's nested `GetTimeStep()` gave it one temporary. Without that, the operands come
  out x,y,z (6 bytes off).
- The cast gives the temporary back.
- Nothing in ProcessPed's own text did. I tried a no-op `(int32)(uint32)`, `(uint32)(...)` on the m_nNextAttackTime
  assignment, `(float)m_nShootRate`, `(int32)GetWeaponAmmo()`, `GetRwObject()`, `(int32)(a - b)` in the MAX, `x = x * 2`,
  and an extra declaration ahead of the function. Two others, `>= 0` (Android's) and `GetMatrix().GetTranslate()`,
  change code.

**Counts.** The cast is one more symbol in every unit, since Timer.h is precompiled everywhere.
- CStats::ConstructStatLine (55a780) went 3 bytes off: the register swap at 0x15a40f/415/433 that
  docs/decompiling.md describes.
- It's paid by leaving out FileLoader.h's `LoadMLO`. libGTASA declares it, but no libGTASA unit defines it and PC has
  none, so it's the same kind of removal as wid's LoadMLOInstance. It was #3499's payment for Stats.
- With that, the build `matches`, but three windows (`count-windows --shifts -2:2`) narrow by one:
  - 5f8180 goes from -2..+2 to -2..+1 (its full window is -4..+1 at -8:8).
  - 4e6f60 goes from -2..+2 to -2..+1 (-8..+1).
  - 55a780 goes from -2..+0 to -1..+1.
- 51a740 (0..2 to 2..2) and 52fe10 (2..1 to 2..2) widen.
- I found no backed declaration left to remove for a -1 in PedGroup's or AEPoliceScanner's headers: every non-PC
  declaration I checked in the shared headers (Draw.h, Maths.h, Vector.h, Quaternion.h, Physical.h, AESoundManager.h,
  pathfind.h, Camera.h) is already left out. So config/count-windows.csv is rewritten, and this PR is a draft for the
  maintainer's ruling on the narrowing.

**Gates** (main 7f8949b15 + this):
- build.py `matches`; both exes start 23343eaae1b8ec10, and the normal exe equals config/gta_sa_normal.sha256.
- try-func --all: 0 failed.
- --nonmatching --link-only: built. check-relocation: 0 bytes with no pointer. link7 --nonmatching --check: exit 0.
- `.bss`, `.rdata` and `.data` groups are all in place. gen-ide --check passes.

**Next:** streaming's head row and IplStore have their own PRs. A backed -1 for 5f8180/4e6f60, or a backed text for
ProcessPed's temporary, would retire this draft's narrowing or its tag.
