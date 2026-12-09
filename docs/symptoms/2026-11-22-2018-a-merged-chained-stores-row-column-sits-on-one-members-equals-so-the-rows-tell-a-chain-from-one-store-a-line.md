# A merged chained store's row column sits on one member's `=`, so the rows tell a chain from one store a line

Family: order

**Symptom:** ours writes `a = b = 0;` (or one store a line) and libGTASA's row on that line has a single column, which
reads as "the same statement" whichever form you hold up to it. Or Android's chain is a few bytes off under cl, and
[11-20-1526](2026-11-20-1526-cl-keeps-the-source-order-of-same-value-tests-chained-assignments-constant-stores-and-an-x87-copys-store.md)'s
chained-assignment bullet (lhd's reading: the `=` columns put the shorter name first) leaves the order to the bytes.

**Try:** work out where the column falls for each form. When clang merges adjacent stores into one, r15c gives the
merged store the row of its lowest-address member's store, at that member's `=`, not at the statement's start,
whichever way round a chain is written. In a chain that is the inner `=` only when the lowest-address member is
written last (aud26 checked every site below against libGTASA's DWARF member offsets). A one-store-a-line form puts
the first store's row at its own line start. So the column says whether the original chained the stores, and in which
order. rct2 (#3829, `~/.cache/gtasa-pc/fm/rct2/`) spliced each form, then ran a whole-file try-func on each:

- `CTaskSimpleJetPack::CTaskSimpleJetPack` (67b4e0, TaskJumpFall.cpp:2930-2950): rows 3538 [16], 3540 [2~ 18] and 3560
  [12] are line-start columns: `\tm_nThrustStop = ` puts its `=` at 16. Our old chains `m_nThrustFwd = m_nThrustStop
  = 0;` and `m_fLegTwistSpeed = ... = m_fThrustStrafe` put it at the inner `=`, further right. One store a line, in
  Android's order, gave the same bytes. Android's chains are 12 bytes off. aud25 (#3837) narrowed one of these:
  `m_pFxSysL` and `m_pFxSysR` are both 9 characters, so 3560:12 fits either name. L before R rests on the brace at 3562
  and on Android's order. Android's `m_pFxSysL = m_pFxSysR = NULL;` chain is 2 bytes off at +ba.
- `CHeli::CHeli` (6c4190, Heli.cpp:99-105): the search-light loop's first body row 111 [3~ 24] is `m_OldSearchLightX`'s
  store at its line's start, two lines after the counter's line (109): a braced body, X first. Braced X then Y matched.
  Braced Y then X is 2 bytes off, and so is the X-first chain.

chn (#3835) swept tyc's line-diff tables with the rule: our chain lines whose column doesn't fit, and runs of one
store a line where libGTASA has one row whose column is a member's length plus ` = `. Every candidate was spliced
(abs's `var2.py`) and then tried with try-func. Chains landed in `CConversationForPed::Clear` (43a770, row 90:45, the
inner `=`: m_LastTimeWeWereCloseEnough's own store; m_LastChange's store merged into m_pPed's `strd` at row 89:9,
the lower address, and 91 is the brace, so both assignments sit on line 90) and in the lane chain
`NewLane = OldLane = 0;` (remote.cpp, carctrl.cpp). The two byte stores merge, and the
column is OldLane's `=` whichever way round the chain is written, so the length puts OldLane second. One store a line
landed in `CTaskSimpleGangDriveBy::PlayerTarget`, `CPlayerPed::CPlayerPed`, `CPed::CPed`'s timers and `CBirds::Render`,
all the same bytes. Where the rows fit a form and cl's bytes don't, the form gets a tag:
`CWaterLevel::FindNearestWaterAndItsFlow` (6e9d70) has one store a line in libGTASA (4293:29 on all four paths) and is
4 bytes off, so its chain stays `FAKEMATCH (#3818)`. A merged store has no row on its other members' lines, so their
order is PC's store order, which cl keeps
([11-20-1526](2026-11-20-1526-cl-keeps-the-source-order-of-same-value-tests-chained-assignments-constant-stores-and-an-x87-copys-store.md)).
In CPed::CPed that order is Attack, Look, TimeOfDeath. Android's order is 2 bytes off there.

**When a chain is split over two rows, the first row's store names the member that takes the expression (lds14,
#3845).** The second row has no right-hand column, because it only re-reads the first member.
`CTaskComplexUseEntryExit::UseEntryExit` (66c350) chained the two headings on one line, as Android does. libGTASA has
rows 6789 [8 26~ 28] and 6790 [8 26]. The store at 6789:26 is `m_fCurrentHeading`'s (mobile's 0x55c), so that line
has the expression. 6790 stores `m_fDesiredHeading` (0x560) with no column for a right-hand side, so it is
`= pPed->m_fCurrentHeading`. Two statements in that order (TaskGoTo.cpp:3992-3993) make 6790 exact, with the same
bytes. 6789 kept one hunk of ours alone. libGTASA has a single column (28) for the whole `spawnrot * PI / 180.0f`,
which looks like a macro (Android's gamelogic.cpp has `DEGTORAD(x)`). PC's code folds the constant (one fmul), and
lds14 left the expression as it was. rsw8 (#3853) then showed cl folds the macro to that same multiply, so the fold
isn't evidence against it, and wrote `DEGTORAD(m_pSpawnEE->spawnrot)` with the name marked as unknown
([11-23-0047](2026-11-23-0047-cl-13-folds-x-times-pi-over-180-into-one-multiply-so-the-folded-spelling-is-never-pc-evidence-and-libgtasas-columns-decide.md)).

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA or Android contradicts needs no FAKEMATCH tag, and the tags here that rest only on that are
history. The evidence is still how to read what the original wrote.
