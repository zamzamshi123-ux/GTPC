# libGTASA's headers are tab-indented, and a header line's columns are the union of every copy, so fit them on token starts at one shift per function

Family: tools

**Symptom:** a header inline's rows in libGTASA sit at other columns than an r15c splice of ours, on lines whose form
looks right. Raw columns differ by the same amount all along a function, or libGTASA has a column that no single
compile of ours gives.

**Try:** compare by column offsets, at one shift per function, and check only that every libGTASA column falls on a
token start of our line.

- **The shift is the indentation (gnr, #4004).** libGTASA's headers are indented with tabs, ours with spaces, so a
  splice of our 8-space text gives libGTASA's column plus 7 on every row of a depth-1 line. General.h's int
  `GetRandomNumberInRange` has libGTASA's general.h:145 at :28, :23, :21 and :16 (inlined into
  `CHandShaker::Process`). The landed text at General.h:46, `return (int32)(num * (max - min)) + min;` in 8 spaces,
  gives :35, :30, :28 and :23, which is the same at +7. The details are in
  [11-23-2320](2026-11-23-2320-every-c-style-or-named-cast-costs-its-unit-one-symbol-wherever-its-parsed-a-functional-cast-costs-none-and-libgtasas-conversion-column-shows-whether-the-cast-was-written.md).
- **The column set is a union (hdi, #4018).** libGTASA's rows for a header line come from every inlined instance and
  every out-of-line copy. So the line holds columns that a single out-of-line compile of ours lacks, and "libGTASA's
  columns are a subset of ours, shifted" fails on correct lines. Test instead that each libGTASA column lands on the
  start of a token of our line.
- **One shift per function, not per line.** A free shift for each line hides real differences: the old `min +
  (int32)(...)` was 6 columns late on every row of its line, which a shift of its own would accept. The shift must be
  the body's tab depth plus our nesting, the same for the whole function. Only a one-line definition gets a free shift.

hdi spliced 2,824 header functions this way (2,753 paired) and found one form. `CEventVehicleHitAndRun::IsCriminalEvent`
has Events.h:999 at :9, :25, :33 and :61 (re-read): the result's compare at :9, the `ldr.w r0, [r0, #0x464]` of
`pDriver` at :25, its `cbz` at :33 and the `IsPlayer` call at :61. The offsets are 16, 8 and 28. Ours was `if
(GetInflictor()->pDriver && m_pInflictor->pDriver->IsPlayer())`, which gives 16, 8 and 26, because `m_pInflictor` is 2
characters shorter than `GetInflictor()`. Reading the second operand through `GetInflictor()` too gives libGTASA's
offsets at one shift, with the same ARM code and cl 13 bytes, and hdi landed that (Events.h:781). The second read
has no inlined record of its own, because clang reuses the first load. Any text 2 characters longer fits the same, such
as `(m_pInflictor)->`, so pick the form the same line already uses and say so.

The 277 functions with a residual were mostly layout: 126 where the original joins lines ours splits (one-line
`Clone`s, the CVector operators), and 72 one-column lines, which only show indentation
([11-19-2311](2026-11-19-2311-a-column-that-stays-put-whatever-the-blocks-depth-is-the-lines-own-mixed-whitespace.md)).
The CPad `*JustDown` family is undetermined: seven texts of `DPadUpJustDown` were spliced and none gives :44, :52, :56
and :66. The kit is `~/.cache/gtasa-pc/fm/hdi/kit/` (README.txt there).
