# Whether a 2D distance pops its y follows an earlier inlined operator-, not the code around it

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** `(CVector(...) - Center).Magnitude2D()`, with x left in the temporary's slot and y on the x87 stack, comes
out two ways in one function. The original squares x first and keeps y until after the root (`fld [x]; fmul [x];
fld st(1); fmul st(2); faddp; fsqrt; fstp st(1)`); cl, at one site, squares y first and pops it (`fld st(0); fmulp
st(1); fld [x]; fmul [x]; faddp; fsqrt`), 2 bytes shorter. Seen in `CTrain::DoTrainGenerationAndRemoval` (6f7900, #284):
the SF track's search loop pops y, where the main track's loop, with the same expression, keeps it on both sides. A
distance that's only compared (`fcomp`, never stored) pops y in the original too.

**Seen:**

| Change | the SF loop |
|---|---|
| none | pops y |
| the main track's block taken out, or only its loop's distance | keeps y (the original's) |
| the main loop's distance with no operator- (`Dist = Dist + 1.0f`, `Dist = x - Center.x`, `Dist = Sqrt(Dist)`) | keeps y |
| the main loop's distance as `.Magnitude()`, `(TrackCoors - Center)`, a named node vector, `GetCoors()` or a difference local | pops y |
| 1 to 8 dead `if (false) Dist = (Center - Center).x;` just before the SF block | pops y, and the SF block's first distance pops y as well |
| 1 to 8 dead `if (false) Dist = Center.x;` there | pops y (no change) |
| 0 to 63 `struct` pads just ahead of the function, the function moved to the file's end, 1 to 3 dead `float`s in three places | pops y |
| the SF loop's node step as `-= 1`, `+= 1`, `%=`, `(n + 1) % N` or `n = n + N`, in 11 mixes | pops y |
| the SF loop's distance as `CVector(x - Center.x, ...)` or `CVector2D(x - Center.x, ...)` | other x87 code, further off |
| the SF block's own `float Dist`, an extra scope round either block, `220.0f > Dist`, `!(Dist >= 220.0f)`, `&& true` | pops y |

So it isn't the symbol count, the file or the code next to the site: an operator- inlined earlier in the function
decides it, as its count doesn't (one dead copy or eight give the same), likely through the temporaries cl gives
inlined calls of one function.

**Try:** nothing here gave the original's form with the original's code. The same "a value kept on the x87 stack past
its last use" difference is what's left in `CVehicle::UpdateTrailerLink` (6dfc50: the time step's `Max` is kept and
`fld [TOW_TRAILER_MAX_POS_DIFF]; fmul st(2)`, where cl multiplies the Max in place) and `CAutomobile::PlaceOnRoadProperly`
(6af420: the rear wheels' HeightFound held on the x87 stack to the store; `/Ob2`, `/G6` and `/Ox` leave it as it is, and
`/Oa`, `/Ow`, `/Op`, `/G5`, `/Oi-` and `/Og-` move far more). When a draft has one of these, look at the
earlier inlined calls of the same function as well as the site itself.
