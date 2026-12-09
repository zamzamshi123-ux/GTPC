# An icl `miss` or `extra` record is a helper call against a written-out body only where the two texts differ at the mapped line, and cl 13 gave both the same bytes at eleven sites

Family: calls

**Symptom:** icl's comparison
([11-22-2235](2026-11-22-2235-libgtasas-inlined-call-lines-place-statements-line-diff-cant-and-icls-kit-compares-them-for-every-function.md))
lists a callee as `miss` (libGTASA has an inlined record that our r15c splice lacks) or `extra` (the reverse), and
the question is whether the original called a header helper where ours writes its body out, or the other way round.
On today's main wro (#3931) found 1,502 `miss` and 474 `extra` records in 9,108 functions. Most of them aren't that
question at all. They're a `.cpp` function clang inlines in one build and not the other, a getter's record that CSE
dropped, mobile-only code, or a pair that line-diff matched to the wrong line.

**Try:** print our text and Android's text at the mapped line for each record, and keep only those where Android's line
has the call and ours doesn't (`miss`), or ours has it and Android's doesn't (`extra`). wro's `triage.py` and
`filt.py` do that, and `site.py SWDIR FILE:LINE` prints one of our lines with libGTASA's rows, records and Android's
text (`~/.cache/gtasa-pc/fm/wro/`). icl's `compare.py`, `report.py` and `show.py` default to `.wt/icl`, so pass
`WT=<your worktree>`. That left 458 records to read by hand. These four functions took the call the records name, and
an r15c splice of each gave libGTASA's records:

- `CEvent::CalcSoundLevelIncrement` (4ac050, Events.cpp:156-158): `CMaths::Pow` at 119 and 120 and `CMaths::Log10` at
  122, one record a line, which is our three statements. Android's one-statement text puts them all on one line.
  `powf`/`log10f` give no records.
- `CRenderer::ShouldModelBeStreamed` (554eb0, Renderer.cpp:1235) and `CCover::ShouldThisBuildingHaveItsCoverPointsCreated`
  (699230, cover.cpp:429): a `CEntity::GetBoundRadius` record at 2694 and at 838, with the CModelInfo/CBoundingBox
  ones nested under it from Entity.h:520. So `pEntity->GetBoundRadius()` it is, where ours went through
  `CModelInfo::GetColModel(...)` (Renderer.cpp) or `GetModelInfo(...)->GetColModel()` (cover.cpp, where Android's
  text writes it out too).
- `CTaskComplexKillCriminal::ControlSubTask` (68e950, TaskPolice.cpp:1239): a `CPlayerPed::GetWantedLevel` record at
  1902, so `FindPlayerPed()->GetWantedLevel()` rather than `->GetPlayerWanted()->GetWantedLevel()`.

For `extra` records, where ours calls a getter that libGTASA has no record for, read the columns, not just the missing
record ([11-23-1237](2026-11-23-1237-a-getter-against-a-member-read-is-settled-by-a-main-file-row-at-the-members-load-column-not-by-a-missing-inlined-record.md)).

**What cl 13 does with them.** All 11 swaps wro measured were byte-neutral, and whole-file try-func gave 0 failed in
all seven files:

| swap | sites |
|---|---|
| `CMaths::Pow`/`CMaths::Log10` against `powf`/`log10f` | 3 |
| `CEntity::GetBoundRadius()` against `CModelInfo::GetColModel(i).GetBoundRadius()` | 2 |
| `CPlayerPed::GetWantedLevel()` against `GetPlayerWanted()->GetWantedLevel()` | 1 |
| `GetRwObject()` against `m_pRwObject` | 2 |
| `GetModelIndex()` (uint32) against `m_nModelIndex` (int16), in a `switch` and in an `==` test | 2 |
| `CColPoint::SetPosition(...)` against a member store | 1 |

So at these sites the bytes can't choose, and the records and columns have to. That doesn't hold everywhere: gvm
(#3933) found getters that change cl's temporaries in PlayerControlFighter
([11-23-1237](2026-11-23-1237-a-getter-against-a-member-read-is-settled-by-a-main-file-row-at-the-members-load-column-not-by-a-missing-inlined-record.md)).

wro left three leads, and two of them are measured already. `CTaskComplexKillCriminal::CreateFirstSubTask` (68dc60,
TaskPolice.cpp:914) has the same GetWantedLevel record at 1501, but it's tagged and count-fragile, so it's still open.
`CCheat::DoCheats` (record 823, cheat.cpp:866) and `CPad::EditCodesForControls` (4469, Pad.cpp:1808) have RV notes.
`GetKeyJustDown(char)` truncates the int counter, and PC indexes the key states with the int itself, so Android's
form gives other bytes (cheat.cpp's note says 37 bytes, and Pad.cpp's gives 0x5ee bytes against 0x5d0).
