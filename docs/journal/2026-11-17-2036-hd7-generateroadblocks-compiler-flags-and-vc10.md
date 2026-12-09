# 2026-11-17: hd7, GenerateRoadBlocks (4629e0): the compiler, the flags and VC10 (notes only)

**Done:** for `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54), tested whether the original's cl 13 ran differently for
this unit. Read the Rich headers, compiled the real text under 41 flag variants with hd3's evaluator (stock and NOLAYOUT
C2), tried pragmas, the function's place in the unit, and outer-test spellings. Then compared VC10's layout of the draft
with Steam's 467280 and ran hd3/hd5's generator through VC10.

**Learned:**
- **Rich headers.** The compact and 1.0 exes have none: the DOS stub is zero up to `e_lfanew` 0x80, with linker version
  7.0, and both have the same timestamp, 0x427101ca. The 1.0 exe holds seven embedded MZ images. Six have Rich headers, all SecuROM's
  (2002 and 2005 timestamps): ids 95/96 (Utc1310 C/C++) at 13.10.3077 and 3052, 90 (Linker710), 94 (Cvtres710), 92
  (Export710), 93 (Implib710) at 3052, 2179 and 2067, 15 (Masm710), and one with VC6-era ids (10 Utc12_C 8047/8966, 14
  Masm613, 4 Linker600). One also has id 64 at build 9466 (one object, probably MASM 7.00) beside Linker512 (19, 8078). Steam's own exe lists 171 (Utc1600_CPP) x503, 170 (Utc1600_C) x171, 158 (Masm1000) x67, 157
  (Linker1000), 154 (Cvtres1000), all at 40219, and 156 (Implib1000, 30319). Its libraries add 131/147 (VS2008 SP1, 30729),
  29/28 (Utc13 C++/C 13.00.9178) x48/x4, 48 (12.00 + Processor Pack 9044, RenderWare's stamp) x121, 25 (Implib700 9210),
  VC6 linker/C (4, 10) and MASM 6.14/6.15 (18, 42). The ids 152 (20115) and 1 (Import0, x221) are left over. So nothing
  in any header says which cl built the game's objects.
- **Flags** (a diagnostic only, as the project has no per-file flags). /O2's parts spelled out, /Ox, /Ob2, /G6, /G7, /GB,
  no /J, no /Gy, /Oa, /Ow, /GS, /GR, /Zi, /Z7, /QIfist, /MD, /ML, /Gf, /GA, /arch:SSE and /Gm give the draft's bytes.
  /Og alone, /O1, /Os, /Oy-, /Ob0, no /GX, /G3-/G5, /Op, /Ge, /Oi- and /Od change bodies or the CFG. In every variant the
  outer else's store stays 6 or 7 blocks from the end, never after the Width arm. Also no change: `#pragma
  optimize("gty"/"p"/"s")`, `inline_depth(0/255)`, `auto_inline(off)`, and the function moved to the top of the unit.
- **Another C2.** The only other 13.00 back end in deps is VC6's Processor Pack C2 13.00.9044. VC6's C1XX can't parse
  VC7's headers, and the 9044 C2 behind cl 13's C1XX exits silently (the IL doesn't fit). No 13.10 or 9466 SP build is in deps.
- **Front end.** `(A && B) != false`, `!!(A && B)`, `A ? B != NULL : false`, `(A && B) ? true : false`, `A != 0 && B !=
  NULL`, `(0, A && B)` and `else if (1)` give the draft's bytes and pre-layout order. A bool with `if (!b) store;` after
  the block does too. The ternaries over ints, `&`, and a ternary store change the CFG. MSVC 7.0 has nothing like
  `__builtin_expect`, and `__assume` sets no branch sense. hd3's 17 outer forms cover the rest.
- **VC10 decides it.** solo37's note already said VC10 doesn't pull the chain on our text, and this brief misread it.
  Checked again: walking VC10's CFG and Steam's together (`cmp10.py`, pad-only and jump-only blocks skipped) pairs them
  edge for edge with no inverted jcc. The one difference is the chain: Steam's blocks 21-25 (the store, then the script
  road block) come right after the node loop's `inc edi; jmp` latch and before the paired search, as in the compact
  exe, and VC10 puts them before the epilogue, as cl 13 does. Two compilers from different decades agree with each
  other on both texts, so the difference is in the source. A compiler variant of the 2005 build would have had to be
  repeated in Steam's 2014 build (docs/symptoms/2026-11-17-2036-*).
- VC10 isn't following text order either: the paired search moved behind the script road block by `goto` still lays the
  chain last in both compilers. hd3/hd5's generator through VC10 (63 one-knob, 1138 random 1-4-knob variants, about
  1.5 s each) put the store 6 or 7 blocks from the end every time, the invented `wtail` edges included.

**Decided:** notes only. No flag or front-end form reproduces the layout, so nothing goes in the build or the code.

**Next:** any future search should check each candidate with VC10 against Steam as well. It's a second, independent
oracle, and 1.5 s a compile. A form has to move the chain in both. The scripts (`ev.py` with DROP/EXTRA/CLBIN, `ev10.py`,
`cmp10.py`, `s10.py`, `flags.py`) and logs are in the scratchpad under `hd7/p`.
