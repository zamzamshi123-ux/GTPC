# 2026-11-17: dad7, CGrassRenderer::DrawTriPlants (5dad00) and the writer of the pair mark

**Done.**
- Notes only; 5dad00 is still 79 (25 registers and stack masked).
- Hooked the sixteen other places in C2 that set the pairing mark, matching on the latch copies' operand addresses:
  none touches them. The writer is the liveness walk's use mark, run just before the second pairing pass; the latch
  steps are made earlier, in the unroller (corrects #3041's reading).
- The mark means nothing reads the stepped temporary after the copy, which is true for every form tried, in tiny
  cases and in 5dad00 (Android's `for`, pointers reassigned in the `for`'s step, a pointer test, a use after the loop).
- Surveyed eight game files: unmarked candidates are only the shared-index variables the second pairing makes itself
  for same-stride candidates on different bases. 5dad00's pointers share one base, so they never get one.

**Left.** A form whose three pointers reach the second pairing as candidates made after that liveness run, then the
counter's count-down. Symptom 2026-11-17-1500.
