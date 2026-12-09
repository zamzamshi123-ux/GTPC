# Steam's build shows code written in both arms

Folded into docs/decompiling.md#dual-matches on 2026-11-15.

Family: flow

**Symptom:** a value one `||` body (or one statement after an if/else) uses is loaded once ahead of the test in our
code, where Steam's VC10 build (and 1.0, where it's readable) loads it on each path and joins the paths later, or
duplicates a clamp into both arms. `CAutomobile::PlaceOnRoadProperly` (6af420): with `if (!bHeightFound || Abs(..) >
Abs(..)) {body}` VC10 hoisted `fld TestColPoint.z` above the bHeightFound test, Steam loads it in the else path and
keeps the Abs test's copy on the x87 stack into one shared body; cl 13 was 12 instructions off in the rear test's x87
use. `CCarCtrl::GenerateOneRandomCar` (430050): Steam has two copies of `MIN(1.0f, MAX(0.0f, FractionBetweenLinks))`,
one per arm of the `Fraction < FractionOfLinkBetweenNodes` test.

**Try:** write the code in each arm. 6af420 matches with Android's nested `if (bHeightFound) { if (Abs > Abs) {body} }
else {body}` and `bHeightFound = true;` moved after the if/else, so the two bodies are the same and both compilers
merge them (with the flag set in the else, as Android's text has it, neither merges them: 0x57b bytes). 430050 with
the clamp in each arm goes 466 -> 166 masked instructions under cl 13 and gets the original's frame. A line table
that shows a body at line 0 (W2) and a Steam diff that loads a value per path point the same way.
