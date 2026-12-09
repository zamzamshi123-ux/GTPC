# A definition order that fits link7's score against libGTASA and PC's own copy evidence must say so in its comment

Family: tools

**Symptom:** a #3750 move takes a unit to 0 out of place, but the order it gives contradicts libGTASA's decl_lines.
The original's copy placement (see
[11-26-1001's copies file](2026-11-26-1001-the-originals-inline-copies-and-function-static-guards-show-its-emission-passes-where-link7-scores-neither.md))
may contradict it too. Its comment calls it the original's order. A declaration order is readable, so it needs no
tag under the 2026-11-24 ruling, but readability doesn't make a claim about the original true.

**Try:** at audit, check each moved function's place against libGTASA's decl_lines (aud72's `libdw.py`, or
`~/.cache/gtasa-pc/fm/fwd/dwlines.json`) and, where there are copies, against PC's copy placement. Then do one of
three things.

- **Replace the fit if a backed order reaches the same score.** In #4179, ComputeEntityBoundingSphere followed
  GetIsLineOfSightClear(ped,...), against libGTASA's order (718 before 1419). aud77 found that PC's held tail
  5f3bf0..5f5d80 is in libGTASA's ascending order (255, 718, 754, 1419, 2042). Its trial pB moved
  ComputeEntityBoundingSphere up to just ahead of ComputeRouteRoundEntityBoundingBox(ped, start, ...) (libGTASA's
  754). That gave 0 of 40 out of place with the same data. #4184 landed it, and PedGeometryAnalyser.cpp:242 is now
  ahead of :265.
- **Keep the fit if no backed order reaches the score, and write that down truthfully.** In #4179,
  ClearSpaceForMissionEntity (libGTASA 6030) sits ahead of DrawDebugSquare (5616), at script5.cpp:697 and :813.
  libGTASA's whole order gives 2 out of place, not 0. It reproduces PC's passes, except that the empty DrawDebugCube
  and DrawDebugAngledCube (5722, 5822) come out early. They would wait if they called ScriptDebugLine3D (5978), but
  neither Android nor the DWARF backs that call. The move stays for the score (aud77). On main (d418e82cb),
  ClearSpaceForMissionEntity has no comment saying so yet.
- **Correct a comment that claims evidence it doesn't have.** #4174 put `CAcquaintance::From` ahead of `operator=`
  and said PC's class "doesn't have a later From". Both libGTASA (From at PedType.h:146, after `operator=` at :121)
  and PC's copies (`??4CAcquaintance` at 441dd0 in gamelogic's late batch, not at the head with From at 441170) say
  From was last (aud74). #4180 rewrote the comment (PedType.h:61-67): it states that evidence and says From-first was
  chosen for link7's score, with the order left to the maintainer. gml found that libGTASA's gamelogic order with From
  last reproduces the original's passes except for UpdateSkip, at 61 against 60. ups's #4186 (open as this is
  written) gives UpdateSkip's hold, and so libGTASA's order and From last at 42.

Compare aud72's Dress case
([11-26-1001's holds file](2026-11-26-1001-cl-13s-holds-forward-calls-hold-callers-an-implicit-member-holds-its-first-user-once-per-constructor-link-and-pass-mates-come-out-in-definition-order.md)).
There PC's emission order contradicts libGTASA's text, so the write-out is a PC/mobile difference, not a fit. A fit
is when libGTASA and PC's own evidence agree with each other and the move goes against both.
