# 2026-11-14: solo32, the `equivalent` game functions against VC10, and the rewritten drafts after #2383

**Done**
- Ran `tools/dual.py` on the 19 game functions recorded `equivalent`. Seven have a `certain` pair in config/steam.csv;
  two (44de00 `LoadSceneForPathNodes`, 45def0 `CPlayerInfo::operator=`) only `likely`, and the other ten none
  (4efb10, 451b70, 52f590, 531f20, 5674e0, 5918e0, 5922c0, 595250, 6f52d0, 6c2230), so those twelve can't be dual.
- **403d60** (the vector constructor iterator Building.cpp emits) is now `dual`: cl 13 equivalent (the crack's three
  nops of padding), VC10 gives Steam's 403d60 exactly. du4 (2026-11-12-1223) had left it as the compiler's own; it's
  recorded from src/ like any other equivalent function, so nothing kept it from dual. config/dual-patch.csv and
  config/gta_sa_patched.sha256 are regenerated (184 dual functions); `make-patch.py --apply` gives that sha256.
- Not dual, Steam's source isn't 1.0's (docs/symptoms/2026-11-14-0645 and 2026-11-12-1223):
  - 45d4b0 `StreamAllNecessaryCarsAndPeds`, 45d6c0 `FindFirstFocusCoordinate`, 45dde0 `IsThisPedUsedInRecording`:
    Steam's inlined `FindSizeOfPacket` has 0x5c for type 5 where 1.0 has 0x58.
  - 45cea0 `DealWithNewPedPacket`: Steam tests the pool index's sign before the flag read.
  - 4600f0 `TriggerPlayback`: Steam has an extra call (75a5f0) after 74e180; the rest lines up instruction for
    instruction.
- Not dual, not understood: 4104e0 `CColStore::SetCollisionRequired`. Steam builds the CVector2D once after the two
  branches' pushes and jump-threads the no-player path; VC10 with our source hoists it above the test as cl 13 does.
  Six forms tried (in its comment); the two that give one call lose cl 13's bytes. Left `equivalent`.
- Step 2: the 18 rewritten drafts (patched and moved, `nonmatching`) outside zsrv's, zyqvolt's, SalihOPP's and
  solo30's files and RenderWare, each set to `equivalent` in a throwaway row and compared with `--flags /DNONMATCHING`:
  none passes. In every one the first difference is outside SecuROM's bytes or a real one at its start (430050's frame,
  0x12c against 0x128), as solo3 found on 2026-11-13 and #2383 measured on all 33.
- Step 3: scanned the asm of every rewritten function still in asm/ for `push r1; mov r1, x; <op> ..., r1; pop r1`
  with an op other than `cmp`: none. The only such sequence is 470510's `cmp`, which #2383 takes. The patched drafts'
  ranges are 5 to 7 bytes at the patch point and I only read each draft's first difference, none of which is a
  SecuROM substitution, so I found none that `--equivalent` doesn't take yet.

**Tool problem (for a tools PR):** `dual.py --diff` on 403d60 prints `VC10 DIFFERS` and `not dual` with both sides'
listings identical and no reason line, where `dual.py` without `--diff` (and `try-func --dual`) says `dual`. A `--diff`
verdict shouldn't be trusted without the plain run.

**Next:** the twelve equivalent functions without a `certain` pair need steam.csv rows before VC10 can say anything.
