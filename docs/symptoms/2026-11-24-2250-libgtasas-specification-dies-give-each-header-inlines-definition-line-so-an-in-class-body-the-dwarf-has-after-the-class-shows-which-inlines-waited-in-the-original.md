# libGTASA's specification DIEs give each header inline's definition line, so an in-class body the DWARF has after the class shows which inlines waited in the original

Family: order

**Symptom:** a unit's function comes out with the held functions at the end of the unit in ours, but in the original
it's in place. Android's text is the same, and ord6's rule
([11-24-1058](2026-11-24-1058-an-inline-that-calls-an-inline-whose-body-comes-later-is-compiled-at-the-end-of-the-unit-and-no-il-releases-its-callers.md))
says something it calls waits. The waiting inline is in a header, and Android's header doesn't show where its body
was. CBike's, CBoat's and CTrain's `Teleport` were held this way (ordz, #4101). They looked like SetPosition's, but
train.cpp's `SetNewTrainPosition` calls only `SetPosition(const CVector &)` and was already in place.

**Try:** read where libGTASA defined each inline. Every inline that libGTASA's DWARF keeps has a `DW_TAG_subprogram`
with a `DW_AT_specification` pointing at the member's declaration in the class. If it has a `DW_AT_decl_line`, the body
was written out of the class at that line of the header. If it has none, the body was in the class, on the
declaration's own line. List them with `llvm-dwarfdump --debug-info` on libGTASA and a short parser
(`~/.cache/gtasa-pc/fm/doc48/kit/spec.py <dump> <mangled-name regex>`, aud55's, prints the declarations' lines and
the specification DIEs' lines). Then compare with our header. An inline our header has in the class, calling another
inline whose body comes later, waits in ours. If libGTASA defines it after that body, it didn't wait in the original.

ordy (#4106, #3750) did this for Placeable.h. In libGTASA's Placeable.h, CPlaceable's class starts at line 63 and its
members are declared at lines 66 to 103. Only two of its inlines have no definition line: the const
`HasFullTransform` and `SetPosition(const CVector &)`. Every other one is defined after the class (CSimpleTransform's
inlines, by contrast, are all in its class):

| inline | libGTASA's Placeable.h line |
|---|---|
| GetMatrix | 114 |
| GetPosition (const, non-const) | 127, 137 |
| GetRoll, GetHeading, GetReverseHeading | 147, 161, 168 |
| GetRight, GetForward, GetUp | 175, 182, 189 |
| SetPosition(float, float, float) | 199 |
| SetOrientation(float, float, float) | 217 |
| SetHeading | 234 |
| TransformIntoWorldSpace (two overloads) | 255, 266 |

Ours had `SetOrientation(float, float, float)` in the class, calling `GetPosition()`, whose body is after the class
(Placeable.h:170-183). So SetOrientation went to the end of the unit, with every caller. In libGTASA it's defined at
217, after GetPosition, so it didn't wait. #4106 declares it in the class and defines it `inline` after GetPosition
(Placeable.h:97, 185-198), with the same body and the same bytes, including cheat.cpp's out-of-line copy at 439a80.
That put 11 functions in the original's place: the Teleports of Bike.cpp, boat.cpp and train.cpp, ProcObjects.cpp's
three, TaskCarAccessories.cpp's two, `CPlayerPed::SetupPlayerPed`, `CTaskSimpleArrestPed::ProcessPed` and
`CAutomobile::Teleport`. `link7.py --compare` went from 292 to 281 of 11810 out of place, in 93 objects instead of 98.
`reorder.py --dry-run --rounds 2` found nothing better for the 16 SetOrientation users still out of place. The same
table explains why `SetPosition(const CVector &)` waits in both: it's in the class and calls the float overload,
defined after the class at 199, as ord6 measured.

aud55 audited #4106 (no PR) and got the same lines, with 22 specification DIEs for SetOrientation at 217, and the same
281 in 93 objects. It found one older comment wrong. Placeable.h:94-96 says the large script handlers and
`CTaskUtilityLineUpPedWithCar::ProcessPed` call the copy at 439a80 and the other callers inline it. In the exe, 24
calls go to 439a80, from the cheats, the pickups, the script handlers, the vehicles' Teleports and more. Only
`CRoadBlocks::GenerateRoadBlockPedsForCar` (461170) inlines it. ordw folded aud55's corrected text into #4110
(Placeable.h:94-96; how to check such a claim is in [2353 (direct
calls)](2026-11-24-2353-check-a-comments-callers-inline-it-claim-with-a-scan-of-the-exes-direct-calls-to-the-copy.md)).
aud55 also found that Placeable.h:37-38's note, from an older change, treats
CSimpleTransform's and CPlaceable's GetReverseHeading as body-less DWARF declarations, citing the DWARF's line 28.
libGTASA declares CSimpleTransform's at 27 and defines it in the class, and defines CPlaceable's at 168, so both had
bodies in the original. #4110 corrected the line to 27; ours still declares both without a body, as nothing calls
them.

The same check works the other way. In libGTASA's matrix.h, `CMatrix::Translate(const CVector &)` has no definition
line, so it's in the class. `Translate(float, float, float)` is defined after the class at 242, and so are
`Scale(float)` at 203, `Scale(float, float, float)` at 213 and `operator*=` at 234. So in the original,
`CQuadBike::PreRender`, which calls `Translate(const CVector &)`, waits: it comes out in the held pass after ProcessAI.
Ours defined `Translate(float, float, float)` in the class ahead of it, so PreRender was in place. matrix.h is in the
precompiled header, and the move costs 4 symbols in every unit, so doc48 left it as a lead. ordw (#4110) took it,
paid with AnimManager.h's and ModelInfo.h's moves: `Translate(float, float, float)` is now declared in the class and
defined after it (matrix.h:107, 145-150), and QuadBike.cpp has nothing out of place. #4110 did the same for four more
headers, from a table of every header inline's definition line ([2353 (DWARF
table)](2026-11-24-2353-libgtasas-dwarf-definition-lines-for-every-header-inline-find-the-headers-where-a-caller-waits-in-one-build-and-not-the-other.md)). What a move like that costs, and what it can do to units that relied on the old body, is in [11-24-2250
(cost)](2026-11-24-2250-moving-an-in-class-inline-body-after-its-class-costs-one-symbol-plus-one-per-parameter-in-every-reader-and-can-make-a-unit-that-relied-on-its-il-start-waiting.md).
