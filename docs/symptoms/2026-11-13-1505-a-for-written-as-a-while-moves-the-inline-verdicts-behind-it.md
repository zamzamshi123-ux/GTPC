# A `for` written as a `while` moves the inline verdicts of the calls behind it

Folded into docs/decompiling.md#closing-a-near-miss on 2026-11-14.

Family: calls

**Symptom:** a generated variant that writes one inner `for (i = 0; i < n; i++)` as `{ i = 0; while (i < n) { ...
i++; } }` (or leaves the increment as the body's last statement) lowers a long draft's differing-instruction count by
a tenth, and the loop's own code is the same either way. `CProjectileInfo::Update` (738b20), the rocket's particle
loop: 179 differing instructions to 145, ours 56 instructions shorter.

**Try:** diff the two compiles of the draft against each other before reading the variant against the original.
Here the loop compiled identically (entry test, the hoisted `(float)numParticles`), and what changed was
further down the function: the flare's `pProj->SetPosition(pProjInfo->OldCoors)` became a call where it had been inline, and
moveVec's Magnitude summed x, z, y where it had z, y, x. The original has SetPosition inline there, so the variant
is wrong, and the call that does need another verdict (`GetRandomNumberInRange(0, 100)`, ahead of the loop) didn't
move. So a loop's spelling is one more thing the inliner's weights for later call sites follow (2026-11-11-1540 has
the loops and branches ahead of a call), and a count that falls because a callee stopped inlining is the draft
getting shorter, not nearer. A wrapping block alone (`{ for ... }`), Android's block round the teargas and rocket
tests, and a separate counter name for the loop all leave the code as it was: it's the increment's place.
