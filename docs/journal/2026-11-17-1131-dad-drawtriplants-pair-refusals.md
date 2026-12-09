# 2026-11-17: dad, CGrassRenderer::DrawTriPlants (5dad00) and the walking-pointer pair refusals

**Done.**
- Notes only; 5dad00 is still 79 (71 registers masked, 25 registers and stack masked). The masked difference is the
  loop's head and latch only, so the statement read (#3011) has nothing else to fix.
- Hooked the pairing routine (ivhook) on ~40 forms: v2/v3 through (uint32)/(int16) indexes, a struct of the same size,
  explicit `TriIdx * sizeof`, `(triPlants + k)[TriIdx - k]`, v2/v3 used after the loop, numTriPlants/triPlants/TriIdx
  address-taken, v2/v3 defined later (around the distance code, after the far test, after the colour), the Android
  `for`, three hand-stepped pointers, a second exit. Every pair had the same stride, def op and marker, with set 0/0
  and flag 0/0, and merged.
- Read the routine's refusals in C2 (symptom 2026-11-17-1131): the marker is the step's block; non-adjacent hand steps
  with a read between are refused (10794ebc); C824 is created empty just before the loop optimiser and nothing in this
  file is added to it.

**Learned.**
- Hand-stepped pointers kept apart step with immediates; the original's `mov eax, 5Ch` shared by three adds means three
  counter-derived pointers on one stride temporary, kept apart by a refusal no tested source reaches.
- A `break`/`return` inside the loop keeps the counter (inc, limit re-read) without changing the pointer merge.

**Not done.**
- What sets C824 (inside 1074650f) and what clears the +21h&10h flag on a candidate's defining operand in practice:
  the next step is a hook printing the defining tuple of each candidate's source symbol, and tiny cases with an inner
  loop that unrolls.
