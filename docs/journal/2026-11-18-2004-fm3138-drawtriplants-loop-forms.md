# 2026-11-18: fm-3138, CGrassRenderer::DrawTriPlants (5dad00) outer-loop forms

**Done.** Notes only; the FAKEMATCH for #3138 (the outer loop as a `while` with TriIdx stepped in the far test's arm and
at the end of the body) stays. 17 loop shapes were tried on top of the accepted text, each scored with
`rank-drafts.py --status matching 5dad00` (first number `--registers`, second plain; the tagged text is 0 / 0):

| Form | Score |
|---|---|
| Android's `for (TriIdx = 0; TriIdx < numTriPlants; TriIdx++)` with `if (dist > farFadeLimit) continue;` | 100 / 127 |
| the same `for`, TriIdx declared in the header | 100 / 127 |
| `for`, the rest of the body in `if (dist <= farFadeLimit) { ... }` | 101 / 128 |
| `for`, the same with `if (!(dist > farFadeLimit))` | 100 / 127 |
| `for`, `if (dist > farFadeLimit) {} else { ... }` | 100 / 127 |
| `for`, `goto next;` to a `next:;` at the end of the body | 100 / 127 |
| `for (TriIdx = 0;; TriIdx++)` with `if (TriIdx >= numTriPlants) break;` at the top | 100 / 127 |
| `while`, one `TriIdx++` at the end, the rest of the body in `if (dist <= farFadeLimit)` | 101 / 128 |
| `while`, `goto next;` to `next: TriIdx++;` | 100 / 127 |
| `if (numTriPlants > 0) { TriIdx = 0; do { ... continue; ... } while (++TriIdx < numTriPlants); }` | 93 / 126 |
| the same with `while (TriIdx++, TriIdx < numTriPlants)` | 93 / 126 |
| `while`, `&triPlants[TriIdx++]` at the top | 86 / 106 |
| `for` also stepping a `PPTriPlant *pCurrTriPlant = triPlants` in the header | 97 / 109 |
| `for` over `pCurrTriPlant` alone, up to `&triPlants[numTriPlants]` | 100 / 106 |
| `for (TriIdx = 0; TriIdx < numTriPlants;)` with the tag's two steps | 0 / 0 |
| `while`, `if (dist > farFadeLimit) { TriIdx++; } else { ...; TriIdx++; }` | 0 / 0 |
| the tag's text with `triPlants + TriIdx` | 0 / 0 |

**Learned.** Every form with one step statement lands at 86 to 101, wherever the step is and whatever jump reaches it
(`continue`, `goto`, an inverted `if`, an `else`). Only the forms where the counter is stepped in two places, the far
arm and the end of the body, give the original's three pointers and its counter, whether the loop is spelled `while`,
`for(;;)` with no step, or an if/else with a step per arm. So the lever is the second back edge with a step of its own,
not the spelling; the latter two are the same invention as the tag, not cleaner. This fits symptom 2026-11-17-1401.

**Not done.** A natural source with two back edges each carrying a step has not been found, and libGTASA's rows (the
latch step on the header's line 242, the far test branching straight to it) lean to Android's single-step `for`.
