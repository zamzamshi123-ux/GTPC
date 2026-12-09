# 2026-11-14: solo37, Steam's build as a second witness for the rewritten drafts

**Done**
- Listed the drafts that are both rewritten and `nonmatching` with a `certain` Steam pair, on current main. Of 31,
  these belong to others or are out of scope: Audio and script*.cpp (zyqvolt), carai.cpp, Camera.cpp's CamControl
  (SalihOPP), carctrl.cpp (#27), Collision.cpp, Automobile.cpp and Vehicle.cpp (zsrv), and d3d9raster.c (RenderWare).
  Five are only `likely`. That left 14. I ran `dual.py --nonmatching --diff` on each and counted the differing
  instructions with relocations normalised:
  45c4b0 0, 612f90 21, 68dc60 48, 4c4570 81, 63e990 102, 4619c0 175, 4629e0 190, 557530 252, 52fe10 258, 45f380 265,
  6513a0 320, 604500 380, 457410 399, 614720 737 (Steam's is about 380 instructions longer).
- **45c4b0** `CPlayerPedData::operator=`: VC10 already matches Steam's 460b10 exactly, so our source is right. cl 13
  differs only where HOODLUM nopped the check. It's a `moved` row with no ranges, so `--equivalent` can't take it, and
  it isn't dual. That needs a tools decision.
- **612f90** `ChooseCivilianOccupation`: VC10 shows the end isn't a switch. With any if-shaped end, VC10 gives Steam's
  whole body (Usage in [ebp-8], compatibleWithThisPedStat in ebx). The switch moves Usage into a register and gives
  `movzx/dec`. In every form I tried (16 of them), both compilers if-convert the end, where Steam and 1.0 branch. The
  switch stays, since it's 3 bytes from 1.0 on cl 13. The note is in its comment.
- **68dc60** `CTaskComplexKillCriminal::CreateFirstSubTask`: I added the DWARF's `pPassenger` local in the first
  passenger loop (line 1518). Android's text doesn't have it. VC10 goes from 48 to 43; cl 13 stays at 35 (1405 bytes).
  Every other VC10 difference comes from the dead model-index store. Steam has it too, as `movzx; mov [ebp+8]`, so it's
  in both builds' source. Keeping m_pCriminal in eax for that store is why both exes put the vehicle in ecx. Neither
  volatile form gives it.
- **63e990** `CTaskComplexEnterCar::CreateNextSubTask`: VC10 differs from Steam only in its FINISHED tail stubs (which
  stub each path jumps to, and their registers). Moving FINISHED-only cases to the front of the switch changes nothing.
  It's the same rotation cl 13 has.
- **4619c0 / 4629e0** roadblocks: most of VC10's difference is Vector.h's bracketed Magnitude (new symptom
  2026-11-14-0815). The DotProduct form gives Steam's slots in both, and 451b70 stays dual with it. The extra
  declaration flips 546 bytes of matched code, so I didn't make the header change. In 4629e0 Steam also stores the
  distance in a float local. The DWARF has no `Center` local, and its line-312 columns fit `if (Distance < 90.0f)`. So
  the script road block now assigns `Distance` without `Center`; cl 13 is unchanged.
- Nothing new is `dual` or `equivalent`. config/dual-patch.csv and the patched sha256 are unchanged.

**Learned**
- VC10 can tell apart forms that cl 13 compiles the same: a bracketed call argument against a bracketed return
  (Magnitude), and an if against a switch (612f90). A VC10 difference that sits inside a shared inline points at the
  header, so check a dual caller of the same inline before changing a draft.
- The DWARF's locals that Android's text dropped (68dc60's pPassenger, the missing Center) are worth trying first
  when VC10 shows a value loaded once into a register where ours loads it twice.

**Next**
- The Magnitude header change, if the maintainer will re-tune what it flips. It would clear this difference from
  every VC10 comparison that goes through Magnitude.
- 4c4570's first NULL test folds in VC10 too, so VC10 gives no new information there. I didn't look at the seven
  drafts more than 250 instructions off (557530, 52fe10, 45f380, 6513a0, 604500, 457410, 614720) beyond the counts.
