# A dead store that keeps a value a variable's definition is told from a numbering probe by sweeping the numbering with and without it

Family: locals

**Symptom:** a cl 13 function matches only with a store that the next statements overwrite, so DSE leaves no code
of it, and without it the difference is a register choice: the original updates a value in its own register where ours
makes a scratch copy. It looks like a numbering probe (class D-P, tagged), and it could be a held definition, which
is a "held register ... the plain text doesn't leave" (class K). UpdateVirtualChannels (4e0450, #2740's site 2), main's
AEPCBankLoader.cpp:501-511:

```cpp
// A stand-in for code the PC binary proves was there ... (dbg, 2026-11-26: ...)
pLoopTimes[VirtualChannel] = LoopStartOffset;
pSoundLengths[VirtualChannel] = SoundLength;
pLoopTimes[VirtualChannel] = LoopStartTime;
```

Without the first store the 72 differing bytes are only `lea edx, [edi + edi]` where the original has `add edi, edi;
push edi` for `LoopStartOffset *= 2`, the lea's scratch pick turning the pSoundLengths and pLoopTimes reloads' edx and
ecx round in both tails, and the branch displacements the lea's extra byte moves (from +38).

**Try:** sweep the numbering with the store and without it. aud92 (2026-11-27, zsrv's scratch `fm/aud92/bl/sweep1.out`,
118 try-func runs):
- without the store, the top dead block cut to 0..47 statements, and the full block plus a second class-V dead block of
  1..64 constant stores: 112 of 112 configurations give the lea. Site 1 moved between 87 and 94 bytes, so the
  numbering did move;
- with the store: 6 of 6 give `add edi, edi`, whatever the block (site 1 at 15, 19 or 30 bytes from +5b).

So it isn't a count effect. The doubled value is LoopStartOffset's live definition held in edi, and DSE drops its
reader after that decision. That fits fmd's proof list ("a held register") and contradicts the D-P exclusion ("only a
different count of temporaries") for this site. dbg's #4214 re-classed it K, comment only. #2269 is the precedent (a
reader gone after allocation, the flag held in bl). This one is weaker, as no extra instruction exists. The earlier
"probe" reading (fmd's D-P list, which the 03:53Z ruling on #3296 took up) was issue-wide, and it still holds for site 1, the 49-statement
block at the top, so #2740 stays open.

The sweep is the test to run on any dead store or dead block whose difference is one register or one instruction:
if every numbering gives the same wrong code without it and the right code with it, it holds a definition. If the
right code comes and goes with the numbering, it's a probe.
