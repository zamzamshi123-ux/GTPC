# 2026-11-23: i1766, FAKEMATCH #1766's bracket sites taken together

**Job:** every `FAKEMATCH (#1766)` tag at once (redundant brackets that only change cl 13's output): the rule for when
cl 13's extra node appears and which source text gives it naturally, applied to each site.

## Notes as I go

- Sites on 8fc5426d7: pathfind.cpp GeneratePedCreationCoors (44e790); Camera.cpp CCam::Process_Editor (50f3f0, two
  tags); World.cpp's four DiCo numerators (GetIsLineOfSightClear 56a490, ProcessLineOfSight 56ba00); hud.cpp
  CHud::DrawHelpText (58b6e0) and CHud::DrawSubtitles (58c250); Vehicle.cpp CVehicle::ProcessBoatControl (6dbce0).
  The issue body still listed the six functions #1805, #1815, #2468 and #2793 had already taken off.
- *hud.cpp, both sites: PC-only code.* libGTASA's CHud::DrawHelpText (438b11) is only a CWidgetHelpText call (Android's
  text has the same), so the stat bar charts have no row anywhere. libGTASA's CHud::DrawSubtitles has no
  bDrawingVitalStats branch (no reference to it among its 524 lines; Android's text has `bUseMessageFormatting` and
  the widget arms only). So both brackets are in PC-only code, where no column can exist: the maintainer's class B
  ruling (#3296, 2026-11-20, CONTRIBUTING.md's "brackets in PC-only code") accepts them with a plain note, as #3521 did
  for #1622, #2661 and #2776. The #3296 triage had put #1766 as a whole in B's other half (libGTASA's columns show no
  bracket), which is right for the other sites but not for these two, added by #2210 and #2272.
- *Process_Editor (50f3f0): both tags go.* libGTASA's 5276-5277 have `+=` at 7 and 6, so both statements start at
  column 1. Alpha: `*` 22, YValues' conversion 24, `/` 32, which is `DEGTORAD(1) * YValues / 50.0f` spaced as usual.
  Beta: `*` 25, XValues 27, `/` 35. `DEGTORAD(1.5f) * ` would put the `*` at 24, so the row has one more character
  ahead of the macro, a `(`, and the `/` at 35 is the bracket closed against it, `(DEGTORAD(1.5f) * XValues)/ 19.0f`
  (or `(DEGTORAD(1.5f) * XValues / 19.0f)`, 477 bytes off, the earlier agents' reading). Whole-file try-func:
  `(DEGTORAD(1) * YValues) / 50.0f` and `(DEGTORAD(1.5f) * XValues) / 19.0f` match, together and each alone with the
  old other line; so do `(DEGTORAD(1.0f) * YValues)` and the written-out `(0.017453292f * YValues)` /
  `(0.02617994f * XValues)`. Plain `DEGTORAD(1) * YValues / 50.0f` is 175 instructions off and plain
  `DEGTORAD(1.5f) * XValues / 19.0f` 171 (cl folds the 1/50 or 1/19 into the degree: one multiply where the original
  has two). Alpha's bracket is then one the columns can't see: `Alpha +=(DEGTORAD(1) * YValues)/ 50.0f` puts every
  column where the plain text does (UB, as #3460's tight `(radius*0.5f)`). The old text had the variable first,
  `DEGTORAD(YValues) / 50.0f` and `(XValues * 0.02617994f) / 19.0f`, which no row allows.
- *GeneratePedCreationCoors (44e790): the tag goes as UB.* Row 2665's one column, the multiply, is at 24. Row 2664
  (`TestDist = MaxRad + 30.0f`, `+` at 20) pins the depth at one tab, where Android's spaced `TestDist * TestDist`
  puts it at 25: the original's line is one character tighter. A tight `TestDist*TestDist` and a tight
  `=(TestDist*TestDist)` both give 24, so the bracket is one the columns can't see, as #3460's. fm2's "no room" read
  assumed the spaced text. Without it: 2 bytes at +211 (the two GetCoors pointers' slots); with #3818's `while` too,
  the same 2; Android's `for (Tries = 0; ...)` 8 lines from +5a.
- *World.cpp's four DiCo numerators (56a490, 56ba00): kept.* clang hoists each function's DiCo out of both arms
  (vsub at line 0, vdiv in the `if`'s row 590:6), as cl does on PC (one fdivp ahead of the jne), so the line has no
  row. The bracket would move columns had clang kept them: it's the CS case (clang merged the evidence), which the
  maintainer kept as debt (#3296), not UB. Plain on today's tree: 4 instructions off in each function (fnstsw after
  the denominator's load). The DWARF has a DiCo in each arm's scope (593, 705), so one DiCo ahead of the `if` is out.
- *ProcessBoatControl (6dbce0): kept.* Row 5095 is tight, `1/(1+1000*m_vecTurnSpeed.x*m_vecTurnSpeed.x)` (`/` 25,
  `+` 28, `*` 33, the member's load 49, `*` 50): no space is left for the inner bracket, so it's contradicted. 5096
  (`*` 44, `-` 63, depth pinned by 5098's `*=` at 21) is the plain spaced text: no bracket. Today's numbers: libGTASA's
  text for both 10 instructions off from +230; 5095's bracket off 6; 5096 plain 4; 5096 with only the inner bracket
  6; 5096 bracketed whole 4. **New:** 5095 as libGTASA has it with 5096 written `(((x * T) - x))` matches: the two
  nodes cl needs can both sit on 5096. That gives 5095 the rows' text, but 5096's three brackets need its `*` at 47
  spaced, or three spaces taken away, so it moves the tag rather than removing it. Not landed.
- *hud.cpp, today's numbers:* DrawHelpText without the bar charts' brackets is 47 instructions off from +86;
  DrawSubtitles without its bracket 85 from +0a.

## The rule

cl 13's extra node is the IL `paren` (crL, #3641): one `#615` scheduler node, one more on every later C2 temporary,
and a stop to constant reassociation (Process_Editor's fold). Every one of these gives the same node: a bracket round
float arithmetic or round a member read through a pointer (fmv's DEGTORAD `(x)`), a macro body's brackets, a
single-use named float, a `const float &` inline parameter, a cast of float arithmetic. So the node is no evidence of
which text made it; libGTASA is. A macro shows as one column for its whole expansion (Bike's steering lock, carctrl's
link directions, ScanBigBuildingList's sector centre: the earlier closes of this issue), a named local as a DWARF local
with a location, an inline as an inlined-subroutine record on the line, and a hand-written bracket as +1 on the
columns inside it and +2 after, unless a space it replaces absorbs it (11-15-1338: the columns can't tell a bracket
from a space). Read each site's row at its pinned depth: where the row has the bracket's character (Beta), it is the
original's; where the plain and the tight bracketed text both fit (Alpha, 2665), it is UB; where the row is tight
already (5095) or the line has no row because clang merged it (DiCo), the tag stays; where no row can exist (PC-only
code, the two hud.cpp sites), class B accepts it.
