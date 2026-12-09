# 2026-11-23: fmo, FAKEMATCH tags in src/Game/ outside Vehicles/, Task/ and Peds/ against today's evidence

**Job:** the open FAKEMATCH tags in src/Game/ outside Vehicles/, Task/ and Peds/, with fmt's three techniques first
(a jump table or switch libGTASA "has", whether a local is ever assigned, if/else-if structure from columns).

## Notes as I go

### CTrafficLights::DisplayActualLight (49dab0), #2808's PedLight

The tag read libGTASA as switching on LightForPeds() at 719. Its rows say otherwise: the inlined LightForPeds has
call_line 719, but the dispatch (the inline's last select and both compares, `cmp r1, #0` and `cmp r1, #2`) is on
720:7, the next line, at an `if (`'s column for that depth. Android's switch, compiled by r15c (line-diff `--android
--keep`), gives the same code but puts the call and the compares on the switch's one line (call_line 352, rows 352 at
the keyword's column). So the original held the result somewhere on 719 and tested it on 720. The DWARF has no new
local for it, so it went to one the function already has: `LightState = LightForPeds();` gives PC's bytes, and under
r15c LightState's location list stays libGTASA's 10 ranges (none in the ped part). ThisLight does the same on both
counts, so that's a T note naming it.

Two more things the DWARF and rows give in the same block, with no tag of their own:
- bPedLights' DIE is `DW_AT_const_value (0)`. Android's `= true` with `else bPedLights = false;` compiles (r15c) to
  const 1. `= false` with `bPedLights = true;` at the end of each arm gives const 0, and the arms' lines then fit:
  693 to 699 and 699 to 707 are +6 and +8, one more than Android's text gives each (the extra store line).
- The flash test is on 733:8, an `if (` at depth 3, and green's draw starts on 734 at depth 3. An `else if` puts it at
  depth 2 with 9 characters ahead. An else block with `if (LightState != LIGHT_GREEN && !(... & 0x100)) return;` and
  then the draw gives both rows (r15c folds GREEN's compare into 720's dispatch, and the surviving test takes the
  condition's first column), and PC's bytes.

All three together: PC matches (whole file), line-diff has no hunk of ours left from 691 to 742.

### CEventPlayerCommandToGroupAttack::AffectsPedGroup (4b2530), #3489

The tag kept ours (the base call inside the test, no b) because Android's form, `const bool b = ...;` with the loop
under `if (b) { ... }`, is 54 bytes off. The tag took the loop's place from Android's text; the columns don't. This
file writes `if(` (7380:5 and 1022-style kw hunks), and the loop body's test is on 7391:6, which is `if(` at depth
2: the loop is at the function's depth, not inside `if (b) {` (depth 3 leaves 2 characters unexplained). The rows
also put b's call alone on 7379 and the test on 7380, and pMembership's declaration (7386) after the test. So:
`const bool b = CEventPlayerCommandToGroup::AffectsPedGroup(pPedGroup); if (!b) return false;` then Android's
pMembership, i and loop. PC matches (whole file), b has no location under r15c as in libGTASA, and line-diff's merge
hunk (7379 and 7380 on one line of ours) goes. The DIE order (libGTASA i, pMembership, b; r15c pMembership, i, b)
is the same for this form and Android's, so it decides nothing here.

### CEventGunAimedAt::TakesPriorityOver (4b0810), #3489

The tag kept an early return and a switch because Android's nested form (iOtherEventType in a block inside the source
test, one return) is 80 bytes off. Two findings:
- libGTASA's type test isn't a switch. Its row is 5615:50, where r15c puts a switch's at the keyword (Android's
  text: col 13 for 50). In this file's spacing (`pOtherEventSource!=m_pAggressorPed` at 5605:6/:25, no spaces round
  the operator), `\t\t\tif(iOtherEventType==CEventTypes::EVENT_DAMAGE ||` has its first `||` at column 50, and r15c
  puts a folded chain's row on the first `||`. So it's an `||` chain, EVENT_DAMAGE first. PC matches with it.
- The returns are PC's own. PC has three copies of CEvent::TakesPriorityOver: inlined at 4b083a (the source ==
  aggressor path, as the fallthrough of `jne`), called at 4b0869 (no type matched) and inlined at 4b087a (no player
  aggressor). cl makes one copy per call in the text, so PC's text has three returns of it, where libGTASA's rows and
  DWARF have the one, inlined at 5629. That's an RV note, so the tag goes.
Android's nested form with the chain is still 80 bytes off (0x5f bytes against 0x90: one base call).

### CEventHandler::ComputeDeadPedResponse (4b9470), #3489's fDistSqr

The tag read libGTASA's `const float fRangeSqr` as Android's constant (0.5625001f). Its DIE says otherwise: a
location, D0, over [37f8aa, 37f8c4), which starts right after the inlined MagnitudeSqr's last vadd (into s0) and ends
after the compare with the literal (3999:19). MagnitudeSqr's call_line is 3990, fRangeSqr's own declaration line. So
the original is `const float fRangeSqr = vDiff.MagnitudeSqr();` ahead of the IsPlayer test, which is our fDistSqr
under the DWARF's name. r15c gives that text a D0 range of the same length, and Android's a `DW_OP_constu 0x3f100002`
over the whole function. PC also computes the magnitude before the IsPlayer call (4b94b7-4b94cb, stored to
[esp+1c]), which cl can't move across the call. Renamed, tag gone, same bytes.

### CIplStore::EnsureIplsAreInMemory (4053f0), #3818: vlt's claim

`int32 areaCode; CEntity *pPlayer = FindPlayerPed(-1); if (pPlayer) areaCode = ...; else areaCode =
CGame::currArea; if (areaCode != CGame::currArea) return;` matches PC and gives libGTASA's code with the test at
the function's depth (1032:5, one column; Android's test inside the if leaves a col hunk). vlt had claimed the site at
13:06, so I reverted it and left the evidence on #3818 for them.

### Tried, not landed

- CCamera::GetFadingDirection (50adf0, #3818): every form (Android's nested if/else, a ?: return, a switch) gives
  libGTASA's 10 instructions under r15c. The direction line's two columns (11300:11 and :29) are 18 apart, the
  member's length, where every spelling with ` == ` puts them 19 apart. Nothing decides the structure; `return (... ?
  ...)` breaks 31 Camera.cpp functions under cl.
- CStats::CheckForThreshold (5595f0, #3489): both epilogues are on 1732:2, a depth-1 `return` (fits one return at the
  end, which ours has; Android's two returns put r15c's epilogue on the `}`), but valid_new_value is const 0 in all
  three of libGTASA's DIEs, where ours (either order of the two stores) gives a 0-then-1 location list. No single-return
  form that never assigns it turned up.

## Learned

- A call inlined on one line with the test that uses it on the next isn't a switch on the call: clang puts a switch's
  dispatch on its own line, with the call. Look for an assignment to an existing local before calling a missing
  local "a switch on the call".
- A bool's `DW_AT_const_value` gives its first value: Android's `= true ... else = false` gives const 1, libGTASA's
  const 0 says the original starts it false and sets it true in the arms.
- A `const` local Android gives a literal may not be one: a location list (not `DW_AT_const_value`) means it held a
  computed value. The range's start, right after an inlined call whose call_line is the local's declaration line,
  says what (ComputeDeadPedResponse's fRangeSqr is the magnitude).
- Count the copies of an inlined call in PC's code before calling a return structure invented: cl makes one copy per
  call in the text, so three copies where libGTASA has one inlined record is PC's own revision (RV), as in
  CEventGunAimedAt::TakesPriorityOver.
- Read a file's spacing from its rows before reading depths off columns: R*'s files differ (`if(` in Events.cpp and
  IplStore.cpp, `if (` in trafficlights.cpp; `a!=b` with no spaces in Events.cpp). With the spacing known, a
  folded `||` chain's row lands exactly on its first `||` (Events.cpp 5615:50).

## Next

- CEventHandler::ComputeDeadPedResponse's `switch (iTaskType)` (untagged): libGTASA's row is 4026:6, `if(` at depth
  2, not a switch keyword. Probably a chain of ifs; worth a try against PC's bytes.
- CStats::CheckForThreshold: a single-return form that never assigns valid_new_value and still returns 1 in the arm.
