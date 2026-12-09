# 2026-11-13: the last two days' FAKEMATCH tags re-read with today's tools (solo4)

**Done.** Went through the open `cleanup` issues created since 2026-11-12, skipping pads (#1259, #1602, #1157, #1600,
#2103, #2205, #2086), zsrv's and zyqvolt's files (Vehicle.cpp, Automobile.cpp, Bike.cpp, Collision.cpp, audio) and
SalihOPP's large Camera.cpp functions. Most of the tags from 2026-11-13 were already written with the commute, frame,
block and inliner logs and say exactly what decides them, so the time went on the ones a short re-test could move.
Nothing closed and no tag removed; each issue below has a comment with what was measured.

| Tag | Function | What it came to |
|---|---|---|
| #2038 | `CCheckpoints::Update` (7229c0) | Only z's add is left without the five locals (4 bytes); its operands are `tv` pointer temporaries tied at 2 mod 4. Unused `int` or `float` dummies don't move them (new symptoms file); Android's `?:` selects (337-420 bytes), `ABS` (283+) and `m_pointDir += CVector(...)` (427) don't match. Stays. |
| #2129 | `CCarCtrl::GenerateCarCreationCoors2` (424210) | Android's line table (`tools/lines.py` in ../gtasa-android on libGTASA.so): rows at 558 (DistanceAlongRoad) and 560 (the array store), 565 the epilogue; `CurrentNode = NewNode` is a register copy with no row, and free lines exist both before (559) and after (561-564) the store. It doesn't settle the order. Stays. |
| #2252 | `WinMain` (748710) | The two copies in the cases' numeric order (2, 3, 4) are 133 bytes off, so the original has the two states' tests next to each other; one body under `case 2: case 4:` is the 5-byte tie. Not enough to call the copies the source. Stays. |
| #2159 | `InteriorGroup_c::SetupPaths` (595590) | Android's `RwV3dDotProduct` still 30 bytes; the game's `DotProduct(const CVector &, ...)` matches, but only through a cast. Stays. |
| #2132 | `CTimeCycle::CalcColoursForPoint` (5603d0) | Android's form still 20 bytes (slots). Stays. |
| #2149 | `CCarCtrl::TestCollisionBetween2MovingRects` (425b30) | Android's initialiser still 123 bytes (prologue). Stays. |
| #2206 | `CBrightLights::Render` (7241c0) | Android's form still 67 bytes; same `tv`-mod-4 family as #2038. Stays. |
| #2163 | `CPed::ProcessEntityCollision` (5e2530) | Android's two calls 2294 bytes, a local of its own 106. A shared slot is also fTopOfCol's and the loop pointer's, so it doesn't prove one variable. Stays. |
| #2164 | `CPointLights::GenerateLightsAffectingObject` (6ffbb0) | Android's single division still 45 bytes, all a five-slot permutation. Stays. |

Read and left without a re-test, as their bodies already give the deciding node, slot or merge from today's logs and
name what would settle them: #2269, #2237, #2238, #2217, #2219, #2244, #2246, #2181, #2182, #2194, #2197, #2264, #2268,
#2303, #2018, #2012, #2145, #2151, #2168, #2251.

**Learned.** The named-local count of 2026-11-13-1448/-1609 moves inlines' reference temporaries (`$T`) only; the
strength-reduced pointer temporaries (`tv`) that rank adds of two members of one array element don't move for unused
locals of any type (docs/symptoms/2026-11-13-2035-*). Android's own `tools/lines.py` reads libGTASA.so's line table, which
can answer "which statement came first" questions on PC tags when both statements leave rows; a register copy leaves none.

**Next.** #2038 and #2206 want a statement-level source of the `tv` numbers; #2129 has no further evidence to find.
