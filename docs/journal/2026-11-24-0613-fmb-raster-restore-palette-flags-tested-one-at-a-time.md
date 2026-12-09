# 2026-11-24: _rxD3D9VideoMemoryRasterListRestore's debug-flag join written as two flag tests, and the odd shapes left (fmb)

**Done.** FAKEMATCH cleanup step 2 (maintainer, 2026-11-24: "right bytes and readable code are enough"), for the odd
shapes: #2670's last tag, the invented `bDebug` join between the palette case's format and its test in
_rxD3D9VideoMemoryRasterListRestore 4cc970 (d3d9raster.c, cl 13), goes. With the format still in a local, the palette
flags tested one at a time give the same bytes:

```c
RwInt32 format = RwRasterGetFormat(raster);
if (!(format & rwRASTERFORMATPAL4) && !(format & rwRASTERFORMATPAL8))
```

The join was there so the demanded-bits pass never saw the test with the shift (symptoms/2026-11-15-1257) and kept
`xor eax, eax; mov ah`. The two single-bit tests keep it too (why wasn't measured; the `&&` puts a branch between the
two tests). The function's notes list two single-bit tests among the forms tried before; with the format in a local
they match. Tried and off: the plain `!(format & (PAL4 | PAL8))`, `== 0`, and the test's value in an
`RwBool palettised` (`? TRUE : FALSE` or `!= 0`): each moves the code of three functions of the file.

d3d9raster.c's try-func is 0 failed; #2670 has no tags left.

## Left in this kind

Tried and left, with the scratch kit in ~/.cache/gtasa-maintainer/fmb/ (logging copies with substitutions):

- #1208 (60ea90's sprint switch): the default's 1.0f HandleSprintEnergy has to stay out of line (block frequency at most
  0.057, weight 74) while RUN's 0.3f inlines. The original's form gives 0.03125 and 0.09375. A plain else (0.0625), a
  `bRunning` bool, the `||` negated first, `&&` first, and `case PEDMOVE_RUN: case PEDMOVE_SPRINT:` sharing a block
  (lowered as a range test, and the weights flip) all differ.
- #2820 (738b20's teargas `if (1)`): GetRandomNumberInRange needs a frequency of at most about 0.165 (0.156 with the
  `if (1)`, 0.3125 without). Its result in a local, the time test as a bool, and the type tests as a switch (0.3125
  still, and the rockets' loop gets cold) don't move it.
- #2356 (6098f0's repeated bMotionHasFatAnims): only `lea [eax + edi - 36h]` against `[edi + eax - 36h]` is left for
  each of five spellings of the sum (one statement, the offset first, the offset in a local, two statements, the
  constant folded into motionGroup).
- #2864 (763310's empty then-arm): the left subtree's test after both arms (as the right one has it) still branches
  `je fail` where the original has `jne` over a `jmp fail`.
- #2735 (Shadows' bracket pad): the plane's height in a `Dist` local leaves one `lea [ebx + esi]` against
  `[esi + ebx]`; `NormOffSet - (...)`, `/ -normal.z` and two locals differ more.
- #4010 (script9's tube colour): the tori's case first in the switch gives the .rdata order but swaps the two case
  blocks; the colour read once ahead of the switch moves more.
- #2518 (Heli.cpp's five incremented locals, a pad): the pads move the `1.0f - Interp` temporary up a pool (tv1035
  to tv1067), which puts m_SearchLightX/Y's second product first. Without them, `const float InvInterp = 1.0f -
  Interp;` gives that order and UpdateHelis matches again, but ProcessControl stays one byte off at 6c75c5,
  `lea eax, [edi + edx]` for the fire test's `m_LastTimeSearchLightWasTooFarAwayToShoot + WaitBeforeOpeningFire`
  (the member read is CSE'd into tv1112, which sorts after the local). The sum in a local (`OpenFireTime`) is worse.
