# Each `for` ahead of a call that's written as a `while` multiplies its inline weight again

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** small packet writers called from one case each of a `switch` in a loop are inlined where the original
calls them, and their neighbours in the other cases are inlined in both. `CReplay::RecordThisFrame` (45e300):
`sub_45bf90` and `sub_45c070` (the BMX and bike packets) scored `early=74 weighted=52` against `inlT=74`, while
`sub_45C150` (early 38) and `sub_45C1B0` (early 29), which the original inlines, scored 26 and 20.

**Seen:** the function opens with three counting loops (vehicles, peds, bullet traces), all `for`, before the packet
loop. With the logging compiler, for the BMX/bike, plane and heli sites:

| Loops written as `while` | sub_45bf90/45c070 | sub_45C150 | sub_45C1B0 |
|---|---|---|---|
| none | 52 | 26 | 20 |
| any one of the three | 63 | 32 | 24 |
| any two of them | 93 | 48 | 36 |
| all three | 148 | 76 | 58 |
| the packet loop itself | 50 | 26 | 19 |

So each `while` scales every later weight by about 1.2 to 1.5, and they compound; the loop round the call doesn't count.
Any two of the three gave the original's bytes (the plane and heli packets stay inline); three called the plane's too.

`CPed::PositionPedOutOfCollision` (5e0820) shows the limit of it: its one `for` as a `while` takes the car node's
`operator-` from 29 to 76, a call as in the original, but also SetPosition (48 to 82), GetHeading and SetHeading (40 to
103) after it, which the original inlines: 0xabf bytes against 0xba0.

**Try:** when a call that the original keeps is a factor of 1.4 to 2 under `inlT`, sweep the loops ahead of it as
`while`s, alone and in pairs, with the logging compiler, and check every other inline after them, not only the one you
want. It's #1803's FAKEMATCH: nothing in the binary tells a `for` from a `while`.
