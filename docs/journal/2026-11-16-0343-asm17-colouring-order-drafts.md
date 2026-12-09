# 2026-11-16: asm17, the game drafts whose gap is a colouring order

**Done:** took the three drafts asm15 left on colouring (40c6b0, 457410, 6513a0), then ranked the game drafts with
`tools/rank-drafts.py` with and without `--registers --stack` and looked at those whose count falls most when
registers are masked (4caae0, 738b20, 63e990, 745920, 4c8e60; the Vehicle.cpp, Automobile.cpp, carctrl.cpp, Camera.cpp,
WaterLevel.cpp, audio and script ones are live claims). None matches; one is closer.

- **40c6b0 `CStreaming::ConvertBufferToObject`, 105 -> 96 masked** (49 with registers and stack masked, as before).
  libGTASA's location list has `size` in r1 for one instruction, the GetCdSize() load: `size` is the sector count, and
  the byte length is `size * 2048` at memInfo.length and at each call (LoadCol, LoadIpl, CVehicleRecording::Load).
  GetCdSize is inlined on line 1623, before memInfo.start (1628), and through the DWARF's `pHasLoaded` (1610). cl now
  makes the byte length a temporary with the original's copy (`shl eax, 0Bh; mov reg, eax`). The registers still
  follow the colouring order: tv512 (index * 20) 85, pStream 84, tv516 (the byte length) 78; the original's needs
  pStream > tv516 > tv512. pHasLoaded everywhere Android has it is 173, in the tail only 150.
- **6513a0** checked for a member read: the DWARF declares m_animId private with no friend, GetAnimId is its only
  reader, and the ComputeCriticalBlendTime sites reuse the switch's register with no inlined entry, which tells
  nothing. Note added; code unchanged.

**Left:**

- 457410 `CPickup::Update`: `this` is split and recoloured over about 250 ranges; no new lever found from the log,
  nothing changed.
- 4caae0 `rwD3D9RasterCopyQuad`: the cube byte's tv331 takes ecx in the second colouring with a tie (ecx=0 edx=0), before
  srcTopRaster's outer piece exists; no natural form found that changes the tie, nothing compiled beyond the log.
- 738b20, 63e990, 745920, 4c8e60: their recorded gaps are a loop top and an inline, scratch turns, a masked flag and a
  frame slot, not a colouring order; not compiled.

**Learned:** a local whose DWARF location lasts one instruction holds the operand, not the result (symptom
2026-11-16-0343).

**Next:** 40c6b0 needs tv512 below tv516 (8 points) with pStream above both; a per-block reading of tv512's references
(a probe store in each block) would say which block to take it out of.
