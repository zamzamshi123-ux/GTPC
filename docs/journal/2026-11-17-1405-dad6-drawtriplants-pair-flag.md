# 2026-11-17: dad6, CGrassRenderer::DrawTriPlants (5dad00) and the pair routine's flag

**Done.**
- Notes only; 5dad00 is still 79 (71 registers masked, 25 registers and stack masked).
- Read what the pairing routine's "+21h&10h" flag is: the last-use mark on the source of each induction temporary's
  latch copy `S = t`. Also: a pair with one candidate flag-clear and the other in C824 is refused too, not only
  both-clear or both-in-C824.
- A logging-compiler probe that treats the flag as clear, on Android's `for` form, gives the original's head and latch
  pointers exactly: three pointers, the `lea`s from the base, `mov eax, 5Ch` shared by three adds. Only the counter's
  count-down is left (the original keeps TriIdx and re-reads numTriPlants).
- Hooked the liveness walk and the operand copy: the latch copies are made after the walk and copies clear the flag,
  so a later writer sets it; not found in the time.

**Learned.**
- The shared stride temporary isn't a refusal of its own: it's what three counter-derived pointers look like when the
  flag keeps them apart, so 11-17-1131's "a refusal no tested source reaches" is this flag.
- The steps sit at the latch only with the step in the `for` (Android's text); the draft's `TriIdx++` at the top puts
  them at the top.

**Not done.**
- The writer of the flag on the latch copies, and a source form that leaves it clear; a source form that keeps the
  counter at the same time (symptom 2026-11-17-1405 lists the forms tried).
