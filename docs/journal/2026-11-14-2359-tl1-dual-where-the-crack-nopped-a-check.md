# 2026-11-14: Dual where the crack nopped a check; `CPlayerPedData::operator=` (45c4b0) is dual (tl1)

**Done**
- Read the three copies of 45c4b0. cl 13's code and the cracked exe's `.HOODLUM` copy (1561cf0) are the same
  instruction for instruction, except that the copy has `push esi`, 10 nops and `push edi` where cl has the first nine
  bit copies of the flags word at 0x34 (46 instructions, +5c to +db). The compact exe is the `.HOODLUM` copy with the 10
  nops dropped, byte for byte. That's the SecuROM check docs/decompiling.md already says HOODLUM nopped, and the
  maker's collapse of it, which is why the compact exe reads an `esi` it never sets.
- `find-rewritten.py` also writes `config/crack-nops.csv`: runs of more than three nops in a moved function's
  `.HOODLUM` copy, listed only where our base's copy is the `.HOODLUM` copy with them dropped and nothing else changed. In
  all 500 copies there's one such run (the others are 66 single nops and 16 threes, SecuROM's padding), so the file has one
  row: `45c4b0,1561d4c,10,45c50c`. `config/rewritten.csv` came out the same.
- `try-func.py`: for a dual function with a row, cl 13's `--equivalent` comparison leaves out one run of cl's
  instructions at the row's address (`cut_nopped`): the shortest after which the original lines up again, with no
  relocation or branch in it and nothing referring into it. The Steam pair then has to be `certain`. `--equivalent`
  never leaves anything out. `dual.py` reports it as `equivalent but for the crack's nops`.
- Recorded 45c4b0 with `try-func.py --dual`. Its run of code fits the slot, so `make-patch.py` (run by `--dual`)
  patched it in: config/dual-patch.csv and config/gta_sa_patched.sha256 are regenerated (194 of 194 patched in).

**Learned**
- It rejects wrong sources. `m_bStoppedMoving` and `m_bAdrenaline` made one 2-bit field, so that only code in the run
  changes: cl 13 still differs after the run, as `esi` and `edx` alternate the other way, and VC10 differs at +65.
  `m_LastHSMissileLOSTime : 30` and `m_bLastHSMissileLOS : 2`, outside the run: cl 13 differs at +24f, VC10 at +253.
  `--equivalent` on the real source: DIFFERS at +5c.

**Decided**
- The status stays `dual`, with the evidence in config/crack-nops.csv and the docs, so the build, the patch and
  report.py need nothing new. The gap is only for a dual function on a `certain` pair, as VC10 is then all that vouches
  for the code left out.
- Where it is is kept in config/, as rewritten.csv is, for the pipelines and anyone else without the cracked exe.
  `find-rewritten.py` checks that the compact exe differs from the `.HOODLUM` copy only by the dropped nops.

**Next**
- No other rewritten draft can use it: config/crack-nops.csv has no other row.
