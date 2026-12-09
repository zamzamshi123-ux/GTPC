# libGTASA's columns tell a MIN/MAX macro from an inline CMaths call or a written-out ternary, and cl 13 gave the inline the macro's bytes at fourteen sites

Family: calls

**Symptom:** a clamp could be spelt three ways: `CMaths::Min`/`Max`, the `MIN`/`MAX` macro, or a ternary written out
at the site. Ours has one spelling and Android's text another, and you don't know which the original used. Or you'd
rather not change it, in case the change costs bytes.

**Try:** read libGTASA's line for the site (`tools/lines.py ... --cols`) and its DWARF. The three spellings look
different there (mmx, #3928):

- **Macro.** Every operation, the loads included, sits at the macro name's column, and there's no inlined-call record.
  `CPedPlacement::FindZCoorForPed` (616920) has its `vmax` alone at row 143:9 (4c2a42), so `MaxZ = MAX(Z1, Z2);`
  (pedplacement.cpp:61). `BreakObject_c::SetBreakInfo` (59d7f0) has the load, the multiply, the add, the `vmin` and
  the conversions of each colour clamp at :59 on rows 876-886. That's nine `MIN(255.0f, ...)`
  (BreakObject.cpp:419-435). Their column is 7 right of the value's start, which may be a cast, so mmx left a note there.
- **Inline function** (`CMaths::Min`/`Max`/`Abs`/`Clamp`, `fabsf`). There's a `DW_TAG_inlined_subroutine` whose call
  line is the site, and the code sits on Maths.h's rows, not the site's.
- **Written out.** The compare gets a column of its own, and so does each member or array load. In
  `CAEWeaponAudioEntity::PlayGunSounds` (503ce0), row 1005 is [3 16 74], which `MIN(fTailVolume, 0.0f)` (the vLeft
  call, AEWeaponAudioEntity.cpp:720) gives exactly. The written-out `fTailVolume < 0.0f ? fTailVolume : 0.0f` adds the
  compare's column.

mmx landed 24 sites in 9 files with the same bytes. Each was checked with whole-file try-func, and an r15c splice of
the edited text (`~/.cache/gtasa-pc/fm/mmx/kit/vgen.py`, `vcol.py`) reproduces libGTASA's columns:

- `CMaths` to the macro: pedplacement, the three TaskInterior `ProcessPed`s (rows 1188/1531/1840:17), SetBreakInfo's
  nine, and fluff.cpp's `CPlaneTrail::Render`.
- Written-out ternary to the macro: PlayGunSounds, `CAEWeatherAudioEntity::Service` (rows 205/217/219) and
  `UpdateParameters`, `CProfile::ShowResults` (rows 78/79), `CAutomobile::DoHeliDustEffect` (rows 11922/11926) and
  `CWaterLevel::FixVertexOnToLine`'s first MinY (row 686).

**The bytes.** `CMaths::Min`/`Max` are the original's if/else (Maths.h:92 and 100). At all 14 of mmx's `CMaths`
sites, cl 13 gave the inlined call the same bytes as the macro, so try the swap before assuming it costs anything. That isn't true
everywhere. The if/else body turned operand or x87 stack order round in five functions when it was measured against
the ternary
([11-14-0741](2026-11-14-0741-cmaths-min-and-max-are-an-if-and-else-in-the-original-the-line-tables-columns.md)).
A clamp whose argument calls the same functions twice on PC is the macro, whatever libGTASA has
([11-14-1522](2026-11-14-1522-a-clamp-that-calls-its-argument-twice-is-the-macro-whatever-libgtasa-has.md)).
So try-func the whole file after each change.

**Where the row can't tell.** If only the select is left on the line, because clang reused the value or shared the
loads with an earlier line, the macro and the written-out form give the same row. That happens at PlayGunSounds' vRight
call (row 1015 has only the call's column) and FixVertexOnToLine's other seven Min/Max lines. A ternary with one
column on both sides is the same, in PopCycle, `DoFade`, `LoadPlatecharsetDat`, `CreateNewMenu`, `GetStringWidth` and
others. Leave these as they are. `IsWanderPathClear`'s lone column, 1602:31, fits neither form. mmx's
undetermined and not-pursued lists are in `~/.cache/gtasa-pc/fm/mmx-result.txt`.

**Inside a macro's argument the operand order is unreadable.** Every row of a `MIN`/`MAX` argument takes the macro's
column, so the order of an add inside it can't be read. `Interior_c::Office_PlaceEdgeDesks`' `MIN(maxDesks, ...)` has
two inlined `GetRandomNumberInRange(0, 2)` copies (the argument expanded twice), with both adds at 96:19, the `MIN`'s
column, and `2 + ...` and `... + 2` give the same rows and bytes (rnd, #4049, in
[the GetRandomNumberInRange file](2026-11-24-0551-libgtasas-dwarf-gives-each-inlined-getrandomnumberinrange-its-min-and-max-so-a-constant-folded-into-min-was-added-outside-and-the-adds-row-gives-the-form.md)).
A doubled inlined-call record is still the macro's sign: a `CMaths::Min` call evaluates its argument once.
