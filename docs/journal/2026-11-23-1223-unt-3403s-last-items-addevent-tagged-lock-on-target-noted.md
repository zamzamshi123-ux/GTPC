# 2026-11-23: #3403's last open items (unt): AddEvent tagged, FindWeaponLockOnTarget noted

**Job:** #3403's open items: untagged forms of ours that libGTASA's rows contradict where Android's form changes the
bytes. Land a row-fitting form with cl's bytes, or tag ours.

**Done:**
- Re-checked every function #3403 lists (body table, ld3's five, p3b's, lps's, and the "cl needs ours" lists of nol,
  lds, lhd, lds2, mac, unp, nst, lhd2, lds4, dmp2, nst2, lds6, uar, epi*, cnr), reading the 551 comments and today's
  source. Almost all are settled: landed by c403 (#3416), c4b (#3424), cnr (#3660), rct2 (#3829), tagged by spl2
  (#3464) and rct (#3818), or given RV/ME/U notes. line-diff with the prelude on main 63be73eb9 shows 0 hunks of ours
  alone for GetNextLine, CalculateMirroredMatrix, both IsHeadOnCollision, GetEventPriority, CalculateBBProjection,
  ResolveReferences, CTimer::Update, Lounge_AddTV, LoadIpls and the CPedGroupMembership constructor. The hunks left in
  the rest are spacing (CEventDanger::AffectsPedGroup's `>`: `a>b*c` against `a > b * c`), the tagged #3464 tests
  (both TakesPriorityOver), one column (DoesNotCollideWithFlyers), or rct2's settled readings (GetHighestPriorityEvent,
  CalcFrustumInfo). CalcFrustumInfo and LoadIpls need a few names in the prelude to compile (FX_RAD2DEG/FX_DEG2RAD,
  MAX_IPLDEFS, FindPlayerVehicle's default argument).
- **Tagged `FAKEMATCH (#3818)`: CPedGroupIntelligence::AddEvent (5f7470)**, rct's "mixed offsets" item. The evidence
  doesn't depend on the offsets: libGTASA's DWARF has its four locals at function scope with no lexical block, the
  rows put every test at depth 1, and nst2's r15c splice of the flat form gives libGTASA's code and scopes. Flat, cl
  keeps the last `return false` copy (after IsMember, the others jumping forward to it), where the original keeps the
  first test's (the others jump back): 72 bytes off from +12, and four other functions of PedGroup.cpp move. None of
  these changed that: `!= true` or `== false` tests, nested pSourceEntity tests, a braced IsMember return,
  `!(... == ...)`. Android's one `||` block for the two Clone arms is 127 bytes off. Same class as
  IsPlayerInPositionForConversation's else (#3820).
- **ME note: CPlayerPed::FindWeaponLockOnTarget (60dc50), pTargetEntity**, rct's "mobile revision" item. libGTASA
  declares it at 2584, but its body is mobile's revision: 474 instructions against PC's 636, similarity 0.48, with
  free aim, a magnetize target and other locals. Declared there, or at the top without the `= NULL`, it's 4 bytes off at
  +3b4 (a frame slot).

**Left, undetermined (no tag):** ChooseDJBanterIndex's `== true` (one column, the same for either form; the
function is mobile-edited around it, with no sunny banter). MarkQuadsAndPolysToBeRendered's `==` order and
AddSingleWheelParticles' BIKE/QUADBIKE order are in ord5's files (WaterLevel.cpp, Vehicle.cpp), and so is
ProcessWheelRotation's switch lead. NUM_BIG_MESSAGE_ROWS has landed.

**Learned:**
- In AddEvent, cl 13 keeps the last copy of a repeated `return false` in a flat run of early returns, and the others
  jump forward to it. An `else` after the first return makes it keep the first one. This is the same mechanism as
  conversations.cpp's. Test spellings and nesting inside the run don't change which copy it keeps.
- FindWeaponLockOnTarget's top-of-function `= NULL` is what pins pTargetEntity's frame slot: without it the slot moves,
  even though the reset before the loops makes the store dead.
