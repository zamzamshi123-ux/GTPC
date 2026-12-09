# cl 13's inliner weighs a small switch's cases by how C2 lowers the switch

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** a call in a case of a two- or three-case `switch` gets the weight of an `if` chain in one function and a
much colder one in another, and a `switch` written for an `if` (or the other way round) moves an inline verdict in one
place and not in another. The block-frequency rule of 2026-11-14-1115 (a switch's targets get 1/N after its range test
has halved) holds only for some switches.

**Try:** work out how the switch is lowered first (2026-11-14-1103: 4 or more case ranges give a jump table; fewer
give a chain of subtractions when every case is one value, the values go up from 0, and a gap is 1 or 2; otherwise
plain compares), then weigh the case:

| Lowering | A case's frequency |
|---|---|
| jump table (4 or more ranges) | 1/2 (range test) x 1/N, N the distinct targets with the default |
| chain of subtractions | 1/N, with no halving first |
| plain compares | an `if`/`else if` chain: each compare halves, in the order C2 writes them |

Measured with a scratch callee (cost78 92, early 89; `weighted` against the frequency it gives by 2026-11-14-1116's
`(6c + c/f) / 7`):

| Caller | weighted | f |
|---|---|---|
| `if (x == 17)` | 101 | 1/2 |
| `switch` with only `case 17` / only `case 1` | 101 / 101 | 1/2 |
| `case 17:` first of 17, 40 / second / the default | 101 / 127 / 127 | 1/2, 1/4, 1/4 |
| `case 90:` third of 17, 40, 90 (as `else if (x == 3)` third) | 178 (178) | 1/8 |
| `case 1:` first of 1, 2 / `case 2:` / the default | 114 / 114 / 114 | 1/3 |
| `case 1:` of 1, 2, 3 / `case 3:` | 127 / 127 | 1/4 |
| `case 1: case 2:` (a range) ahead of `case 3:` | 127 | 1/4 |
| `case 1:` of 1 to 4 / of 17, 40, 90, 200 | 203 / 203 | 1/10 |
| under an `if` in `case 1:` of 1 to 4 | 330 | 1/20 |

So a one-case `switch` is weighed as the `if` it compiles to (`CProjectileInfo::Update`'s teargas test as a switch,
738b20, stays at 56), and only a table or a chain of subtractions spreads the flow over the targets. The scratch files
were t.cpp and t2.cpp in a scratch folder, compiled with `tools/logging-cl.py /nologo /c /O2`.
