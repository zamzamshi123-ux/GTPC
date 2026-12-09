# A compare at the switch keyword's column is a one-case switch when the operand's load or the case body's row three lines down confirms it; a braced arm's closing brace puts a local's select there too

Family: flow

**Symptom:** ours tests `if (x == k)`, and libGTASA's row has the compare at a bare statement column, d+1 at tab depth
d. Or ours has a `switch`, and libGTASA has the compare and the operand's load together at a condition's start.

**Try:** write the form the compare's column gives. aud33's rule
([11-20-1528](2026-11-20-1528-a-one-case-switch-that-returns-is-if-x-ne-k-return-b-return-a-under-cl.md),
[11-20-1052](2026-11-20-1052-a-switchs-compare-chain-takes-the-switch-statements-column-an-if-chains-the-conditions.md))
is that a `switch` puts its compare at the keyword and the operand's load at the operand, 7 to the right for `switch(`
or 8 for `switch (`. An `if` puts the load and the compare together at the condition's start, d+4 for `if(` and d+5
for `if (`. swi (#3956) ran an instruction-column test over every line cov's tables pair with libGTASA: 9,139 `if (..
==/!= ..)` lines and 999 `switch` lines (`~/.cache/gtasa-pc/fm/swi/kit/scan2.py`, then `filt.py`). It found 30 `if`s
with the compare left of the condition's start, and one `switch` with an `if`'s layout. Seven tests landed in seven
files, all with the same bytes. A tab-indented r15c splice of each form showed that only the landed one gives libGTASA's
columns. The sweep added four rules to aud33's:

- **With no load in the main file, the compare's column decides alone.** In `CBoat::PreRender` (6f1180), row 415:2 is
  `cmp.w r0, #0x1e4`, and the model index's load is on `Core/Entity.h:239:40`, because `GetModelIndex()` is inlined. The
  splice puts the compare at :2 for a switch, :6 for `if (` and :5 for `if(` (boat.cpp:235). But neither check below
  confirms it: there's no operand load to place, and the first body row, `if(m_aBoatNodes[BOAT_FLAP_LEFT])` at 417:6
  (depth 2), is two lines below the test, where the landed `switch` / `{` / `case` layout puts it three below and
  `CBoat::Render`'s one-case switch in the same file has its body three below (694, 697). The column rules the `if` out,
  so the switch stays, with its layout undetermined (aud36).
- **An if-converted compare at the keyword can be a braced arm's closing brace (aud36 corrected this).** Under r15c an
  `if (x == k) y = K;` keeps its compare at the condition's start even when it becomes `cmp`/`it`/a conditional move.
  But a local set in both arms of a braced if/else gets its select, compare included, on the true arm's closing `}`, at
  the statement column
  ([11-21-1958](2026-11-21-1958-a-selects-row-and-column-give-the-source-shape-ternary-if-else-braced-or-not-init-then-if-or-switch.md)'s
  table). `CDarkel::DealWithWeaponChangeAtEndOfFrenzy` (43d7a0) has `cmp r4, #0x34; it eq; moveq r4, #0x1c` on 903:2,
  which swi read as a switch. Two more facts rule that out: `WeaponType`'s load is on 900:6, three lines above (`if (`
  one tab in; a switch puts it at the keyword's line, 7 or 8 right), and `RealWeaponType`'s range is [+1e,+10e) in r4,
  starting after the select. An r15c splice of the switch (on either operand) or Android's `= WeaponType` then `if`
  gives [+16,+1e). `eWeaponType RealWeaponType;` then `if (WeaponType == WEAPONTYPE_UZI_DRIVEBY) { RealWeaponType =
  WEAPONTYPE_MICRO_UZI; } else { RealWeaponType = WeaponType; }` gives 900:6, 903:2 and [+1e,+10e) exactly, and cl 13
  gives the same bytes (darkel.cpp:352-361; the else arm's braces have no row either way). So check the operand's load
  and the local's range before reading an if-converted keyword-column compare as a switch. `CDarkel::StartFrenzy`'s
  select at 718:2 is the same shape: the braced if/else splice gives it and `RealWeaponType`'s [+32,+80) exactly, and
  rvs (#3980) has since landed it in place of its RV note.
- **The case body's row is a second check.** A one-case switch adds `{` and `case k:` lines, so its body's first row
  is three lines below the test, where an `if`'s is two. In `CEventScanner::ScanForEventsNow` (6053d0), the compare is
  on 3711:2 and the timer reset's code starts on 3714:5 (PedIntelligence.cpp:2552-2555). In
  `CTaskComplexDiveFromAttachedEntityAndGetUp::CreateNextSubTask` (6577f0), row 2653 has :2, :9 and :21, and the call
  is on 2656 (TaskCollisionResponse.cpp:1693-1696). A braced case adds one more line. In
  `CTaskComplexFallAndGetUp::SetDownTime` (6787a0), the test is on 597 (:2, :9, :21) and the cast's row is 601. In
  `FxSystem_c::UpdateBoundingBoxCB` (4aa9a0), the compare is on 1085:2 and the first inner test is on 1089:8, a depth 3
  `if (` (TaskJumpFall.cpp:679-687, fxSystem.cpp:549-553).
- **A pair 7 or 8 apart can be chance, so require the compare at the keyword.** In
  `CTaskComplexExtinguishFires::CreateNextSubTask` (698110), row 570 has the compare at :7 and `m_pFire`'s load at :14.
  That is 7 apart, but three tabs in, `if(pFire==m_pFire)` puts the condition's start at 7 and `m_pFire` at 14, and a
  switch would put its compare at :4. Ours stays an `if` (TaskThreatResponse.cpp:448).

The rule works the other way too. `CTaskComplexInWater::CreateNextSubTask` (635110) has the `m_pSubTask` load and the
`cmp.w` together on 6248:5, which is `if(` one tab in. `GetTaskType` is at :17, and `pTaskSwim`'s declaration is two
lines down (6250:51). A splice of Android's switch gives :2, :10 and :22, so it became an `if` (TaskBasic.cpp:2924). A
load at the keyword can't be read the same way. In 70 of the scanner's `switch` hits it came from a jump table, whose
`ldr` also sits at the keyword. The leads swi didn't land are in `~/.cache/gtasa-pc/fm/swi-result.txt`. Among them are
two-value tests at a keyword (`CObject::Explode`'s `orr; cmp; bne` on 1893:2, a two-case switch), `!=` tests at a
keyword that need a `default:`, and `CCarCtrl::GenerateOneRandomCar`'s two tests, which wait because that function is
count-fragile.

**Round 2 (swi2, #3965): a leading `||` also puts the compare at the keyword's column.** swi2 worked swi's leads,
splicing each candidate with the exact text it then landed. When an `||` or `&&` starts a continuation line at the
`if`'s own column, clang folds the two tests into one compare and gives it the operator's column. The `if(` line above
then has no row of its own. `CObject::Explode` (5a1340) has `orr r0, r0, #0x2; cmp r0, #0xca; bne` on 1893:2, the `||`.
A switch splice also gives :2, but libGTASA's `else if(` on 1899:10, at depth 1 six lines down, leaves no room for one.
Android's one-line `if` gives :53. `if (... \n|| ...)` gives 1893:2 and every other row exactly (Object.cpp:1176-1179).
`CPhysical::PositionAttachedEntity` (546ff0) is the same: `movw; cmp; it ne; cmpne.w` on 5810:3, where the one-line `if`
gives :49 (Physical.cpp:1939-1940). So a compare at the keyword's column is a switch only if the line above has code of
its own, or if the body's depth or the else layout rules out an `if`. Both sites stay `if`s and only their layout
changed. swi's lead above, which read Explode's compare as a two-case switch, was wrong. aud36 (#3969) checked swi's six
keyword-column sites against this reading, and it fits none of them. Each has a single equality compare: boat 415:2
`cmp.w r0, #0x1e4`, SetDownTime 597:2 #0xcf, Dive 2653:2 #0x386, ScanForEventsNow 3711:2 #0, darkel 903:2 #0x34 and fx
1085:2 #0. There is nothing for a second test to fold into, and no `||` line under an `if(` line: ScanForEventsNow's and
fx's compares are their functions' first rows, Dive's follows the prologue, and SetDownTime and Dive have the operand's
load and call on the compare's own line, at :9 and :21. (darkel's turned out to be a braced if/else, as above.)

Six tests became switches, all with the same bytes. In each, the case body is a level deeper than an `if`'s:

- `CWorld::RemoveEntityInsteadOfProcessingIt` (563a10): `cmp r0, #0x3` on 4810:2 with `GetType` inlined, and the ped
  test on 4813:8. It is now `switch (GetType())` with the ped case and a `default:`, in libGTASA's line order
  (World.cpp:563-574). Ours had `!= ENTITY_TYPE_PED` first, standing in for cl 13's switch layout.
- `CStreaming::GetDiscInDrive` (40e9b0): the compare on 930:2 and `CdStreamRead` on 933:3, three lines down at depth 2.
  An `if` gives :5/:6 and depth 1 (streaming.cpp:478). libGTASA's closing brace is on 947, 13 lines further than
  ours, but the rows can't say what those lines hold, so nothing was added for them.
- `CTheScripts::ClearSpaceForMissionEntity` (486b00), the first loop's type test: the compare on 6065:5 at the depth-4
  keyword, with the inner test and the store a level deeper on 6071:11 and 6073:29 (script5.cpp:853).
- Both `StopCurrentSpeech`s (4e3fb0, 4e4e80): rows 1614 and 3209 each have :2 (the `cmp r0, #0x5`), :10 and :52, and
  the bodies are on 1634:8 and 3230:8. :52 is 42 columns right of :10, the length of
  `CAEPedSpeechAudioEntity::s_PedSpeechSlots[`. So an operand column far to the right of the obvious text can be a
  class qualifier. Both are now `switch (CAEPedSpeechAudioEntity::s_PedSpeechSlots[m_PedSpeechSlotID].GetInUse())`
  (AEPedSpeechAudioEntity.cpp:731, 1314). The pedless one's `if (m_bPlayingSpeech) { ... }` also became `if
  (!m_bPlayingSpeech) return;`, as the ped one's is. libGTASA has the `!` and the member on 3205:6/:7, and everything
  after it at depth 1 (3237:2, 3239:19, 3240:20) (AEPedSpeechAudioEntity.cpp:1311).
- `CCarCtrl::GenerateOneRandomCar` (430050), both `CarRating != CARRATING_COPS` tests: 1165:7/:15 and 1525:7/:15,
  with the cops bodies three lines down (1168, 1528). Both are now `switch (CarRating)` with COPS, POLICEBOAT and
  `default:` (carctrl.cpp:828, 1191). The function is count-fragile, but a body change adds no symbols, and crX's
  cwprobe kept it at 0.

The three-lines-down body row held at every landed site. One check went the other way.
`CEventDamage::ComputeDamageAnim`'s if-chain is backed: its hit-zone dispatch (3338:9) and stomach direction test
(3420:10) have the load and the compare together at an `if (`'s condition start, and Android's switch would put the
compare 4 to the left. libGTASA's R* source indents `case` one level inside its `switch`, so its case bodies sit a tab
deeper than ours (4813:8 against our :7). That's whitespace only, and the repo's case-at-switch-level style stays. The
leads left are in `~/.cache/gtasa-pc/fm/swi2-result.txt`, among them GenerateOneRandomCar's EXECUTIVE/POORFAMILY test
inside the new `default:`, which Android writes as a switch. lds20 (#3976) settled it as an if-chain: libGTASA has the
operand's load and the first compare together at the condition's column (1211:13), and a switch splits the two. A real
switch also puts its later compares on line 0, so line 0 doesn't separate them, and only the first compare's place
against the load does
([11-23-2320](2026-11-23-2320-a-merged-if-chain-keeps-its-first-compare-with-the-operands-load-at-the-conditions-column-a-switch-splits-the-two-and-line-0-for-the-later-compares-shows-neither.md)).
