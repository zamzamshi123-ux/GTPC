# Whether a 2D distance keeps its y on the x87 stack is a function-wide budget, spent in source order

Folded into docs/decompiling.md#the-x87-stack on 2026-11-15.

Family: floats

**Symptom:** as in
[2026-11-11-1646](2026-11-11-1646-whether-a-square-pops-its-operand-follows-an-earlier-operator-minus.md): an inlined
`(CVector(...) - Center).Magnitude2D()` that's stored keeps the y difference to the end (`fld [x]; fmul [x]; fld st(1);
fmul st(2); faddp; fsqrt; fstp st(1)`) in the original, where cl squares y first and pops it (`fld st(0); fmulp st(1);
fld [x]; fmul [x]; faddp; fsqrt`), 4 bytes shorter. Seen in `CTrain::DoTrainGenerationAndRemoval` (6f7900, #284), the
SF track's search loop: the last of the function's eight distances.

**Seen:** measured on the draft preprocessed with `/EP` and compiled with the build's flags, one change at a time, by
which of the eight distances keep y (K) or pop it (P), in the listing's order (station, wagon, the pending case's two,
main first, main loop, SF first, SF loop). The draft gives `KKPPKKKP`, the original `KKPPKKKK`. The two in the pending
case, which are only compared, pop in both.

| Change | Result |
|---|---|
| none | `KKPPKKKP` |
| `if (false) Dist = (aStationCoors[0] - aStationCoors[1]).x;` as the function's first statement | `KKPPKKPP`: the SF block's first distance pops too |
| two of them | `KKPPKPPP`: the main loop's as well |
| one at the start of the pending case, after the SF block | no change |
| a dead `CVector(1.0f, 2.0f, 3.0f).x`, a dead `CVector v = aStationCoors[0];` or a dead `(-aStationCoors[0]).x` at the start | `KKPPKKPP` |
| a dead `CMaths::Sqrt(Dist)`, `aStationCoors[0].Magnitude2D()` or `FindPlayerCoors(-1).x` at the start | no change |
| a live `aStationCoors[0].Magnitude2D()` stored at the start | no change |
| the same in a `for` of 6 at the start | `KKKPPKKPP` (the new one, then the SF block's first pops) |
| the station loop's distance as `Magnitude2DSqr()`, `sqrtf(aStationCoors[S].x)`, `FindPlayerCoors(-1).x` or `1.0f` | the SF loop keeps y |
| the wagon loop's distance as `pTrain->GetPosition().x` | the SF loop keeps y |
| the main loop's distance without an operator- (gb5) | the SF loop keeps y |
| the station loop's as `aStationCoors[S].Magnitude2D()` (no operator-, no FindPlayerCoors) | no change |
| the main track's first distance, or the SF block's first, as a plain `.x` | no change |
| `if (true)`, `&& true`, `|| false`, a `do { } while (false)` or a `for` of 1 round any of the distances or loops | no change |
| 1 to 6 `GenTrain_TrainConfig++;` or float statements at the start, the station loop as a `for` or `do` | no change |
| `CVector2D` for the station's distance | `KKPPKKPP` |
| TrackCoors set member by member or from `GetCoors()`, Center as a direct initialisation, the wagon's operands swapped, Android's `&=` in the wagon loop, the tunnel test's operands swapped, the station's difference in a local or by FromSubtract | no change |

So each site is given the kept form while something lasts, in source order: code after the site never changes it, and
what comes before it does, one site per extra item. What spends it isn't the number of temporaries or of inlined calls:
dead CVector temporaries do, a live `Magnitude2D` does inside a loop and not outside one, and the station's
temporaries don't while its square root does. Branch weights don't move it.

**Try:** when a kept-or-popped difference is at the end of a function, look for an earlier site that the original
may have written without spending the budget, rather than at the site itself. For 6f7900 none of the forms above
leaves the other seven distances as they are, so the original wrote something before the SF loop that isn't in this
table.
