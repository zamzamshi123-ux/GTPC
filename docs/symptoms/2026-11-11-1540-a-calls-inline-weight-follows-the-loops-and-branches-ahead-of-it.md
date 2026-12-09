# A call's inline weight follows the loops and branches ahead of it, before they're folded

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** cl inlines a small function where the original calls it, and the logging compiler shows `early` above
`inlS + 5` but `weighted` under `inlT`. Seen in `CTrain::DoTrainGenerationAndRemoval` (6f7900, #284): its
`SetTrainSpeed(pEngine, MIN((float)NewSpeed, MaxSpeed))` scored `early=38 weighted=49` (inlT=74), and the inlined body
also made the frame 4 bytes bigger.

**Seen:** `weighted` is `early` scaled by how often cl thinks the call's block runs, and that's worked out from the
function's control flow as written, before constant tests are folded and wherever the branch is:

| Change, at the call or anywhere ahead of it | weighted |
|---|---|
| none | 49 |
| `if (bDisableRandomTrains) return;`, `if (bAllInMem)` or the `> 60.0f` test taken away (any one) | 41 |
| `if (true)` round the call, a second `if (bDisableRandomTrains) return;`, or `&& true` added to the `> 60.0f` test | 67 |
| `if (pEngine && pEngine)` round the call | 102 |
| `\|\| false` added to the `> 60.0f` test | 44 |
| the call's float argument a constant | 46 (`early` 35) |
| the carriage loop `while (*p) { ...; p++; }` as a `for` | 33 |
| the station loop `for (Int32 S = 0; S < 6; S++)`, 70 lines earlier, as `Int32 S = 0; while (S < 6) { ...; S++; }` | 84 |
| a vehicle-loop `for (CTrain *p = v; p; ...)` as a `while` | 119 |

Tests of equality (`if (a / f == b / f) return;`), the number of `case`s in the switch round it, a `default:`, the
argument's form and nesting the exit as an `if (!x) { ... }` changed nothing. The station loop as a `while` compiles
to the same bytes there, and with it the call is no longer inlined and the frame is the original's: the function went
from 833 bytes off to 76.

This is [the `while` of 2026-11-11-0425](../decompiling.md#calls-and-inlining-calls)
again, but there the loop came straight before the call, and here it's the first statement of the function, with three
loops, a switch and a dozen tests between it and the call.

**Try:** when a call inlines on one side only and `weighted` is short of `inlT`, look at every loop ahead of it as well
as its own block: a `for` and a `while` over the same thing give the same code and other weights. The logging compiler
gives a weight in a few seconds, so sweep the loop forms with it before comparing bytes.
