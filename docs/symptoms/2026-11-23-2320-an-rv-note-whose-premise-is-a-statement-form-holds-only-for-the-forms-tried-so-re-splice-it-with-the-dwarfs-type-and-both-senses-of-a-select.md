# An RV note whose premise is a statement form holds only for the forms tried, so re-splice it with the DWARF's type and both senses of a select

Family: flow

**Symptom:** a site carries an RV note (accepted on #3296: PC's own code rules out mobile's form, so libGTASA
describes another revision). The reason it gives is a statement or control-flow shape, such as "only a switch gives
this compare's column" or "the if/else gives other bytes". So the note rests on the forms someone tried, and forms
found since may give both libGTASA's rows and PC's bytes.

**Try:** re-test the note with the form rules that came later, splicing our exact text into Android's file (r15c) and
running cl 13 on the whole file. The rules are the braced arm's closing brace (aud36), leading `||` and `&&` lines
(swi2), split stores (tal) and the location-list shapes (vlt). rvs (#3980) did this for every RV note whose premise was
a form, and five fell, all with the same bytes. Its kit is `~/.cache/gtasa-pc/fm/rvs/kit/rvx.py`. Each row and list
below was re-read:

- **`CDarkel::StartFrenzy` (43d3b0).** The note said only a switch gives the compare and select at 718:2 (`cmp.w r11,
  #0x34; mov r4, r11`), and a switch isn't PC's bytes. A braced if/else gives 718:2, because the select of a local set
  in both braced arms goes to the true arm's closing `}`, and it gives `RealWeaponType`'s range, [+0x32,+0x80) in R4,
  which starts after the select. The old `?:` put the compare at the condition's column (:19). darkel.cpp:228-235 is
  the same form as DealWithWeaponChangeAtEndOfFrenzy's
  ([11-23-1635](2026-11-23-1635-a-compare-at-the-switch-keywords-column-is-a-one-case-switch-when-the-operands-load-or-the-case-bodys-row-three-lines-down-confirms-it-a-braced-arms-closing-brace-puts-a-locals-select-there-too.md)).
- **`CTimer::Resume` (561a00).** The rows are 411:5 for the first test, 414:15 for `gSuspendDepth--` on its own line,
  421:1 (the closing brace) for the depth test's return, 419:25 and :16 for `time`'s call and store, and 420:26, :24 and
  :16 for `oldTimerValue += time - suspendTimerValue`. All of them are at depth 1. rvn's trial of that shape declared
  `time` as `UInt32`. The DWARF's `time` (decl_line 419) is a `uint64`, and with that type the shape gives PC's bytes
  (Timer.cpp:167-183). So check the DWARF's type before you declare a backed local
  ([11-21-0532](2026-11-21-0532-a-dwarf-locals-type-of-another-underlying-type-must-be-compiled-bool8-for-bool-goes-either-way-and-int32-for-a-16-bit-compare-doesnt-fit.md)).
- **`CWeather::Update` (72b850), `bPlayerInAir`.** This note was accepted on #3296 (aud7's; it was #3489). libGTASA has
  the first test's call at 857:5, a `cbz` at 858:2 (a leading `&&` one tab in), and at 858:82 `movs r1, #0x0; cmp r0,
  #0xfe; it ne; movne r1, #0x1`, with `movs r1, #0x1` on line 0 for the `cbz` path. r1 is 1 when the task isn't CLIMB
  (0xfe), so the select's register holds the opposite of the local. `bPlayerInAir`'s list is const 0 over
  [+0xc74,+0xca8), 0x34 bytes from the first call, and const 1 from there. aud7 took r1 for the local and wrote the
  local as its negation. `bool bPlayerInAir = false;`, then `if (` the task and `&& ... ==
  CTaskTypes::TASK_SIMPLE_CLIMB) bPlayerInAir = true;` gives the `cbz`, the select and the list, with the same sense as
  PC's code. The negated forms give `cmp`/`bne` and a 0x36-byte const 0 range (weather.cpp:516-519).
- **`CCarCtrl::SetUpDriverAndPassengersForVehicle` (4217c0).** `f`'s DIE is on 1930, in a lexical block, and its range
  is [+0x7a,+0x8c) in D0, from the compare. The compare and the conditional increment (`vcmpe.f32 s0, s20; ...; it lt;
  addlt r5, #0x1`) are at 1931:15, which is the `+=`: `const float f = CGeneral::GetRandomNumberInRange(0.0f, 1.0f);`
  then `nPassengers += f < 0.125f;` (carctrl.cpp:1412-1413). Android's `if (f < 0.125f) nPassengers++;` puts them at the
  condition's column (:7).
- **`CTaskComplexEnterCar::GetCameraAvoidVehicle` (63a690).** Its `||` chain became a jump table at the first `||`
  line. Leading `||` lines and a braced return give that
  ([11-23-2320](2026-11-23-2320-a-merged-if-chain-keeps-its-first-compare-with-the-operands-load-at-the-conditions-column-a-switch-splits-the-two-and-line-0-for-the-later-compares-shows-neither.md)).

So a select's register isn't the local. When a note reads a local's sense from a select, splice both senses and
compare the instructions and the const ranges. `CGameLogic::Update`'s note fell another way: its premise was the
instruction order, and r15c reorders that
([11-23-2320](2026-11-23-2320-r15c-can-test-the-second-side-of-a-cheap-and-first-so-read-the-source-order-from-the-and-columns-not-the-instructions.md)).

Three notes held. `GenerateOneRandomCar`'s `bPoliceChaseCreated` flag form (Android's shape with our tests) differs
under cl 13 only at +0x445, where a SIB's base and index swap (`[eax+ecx]` against `[ecx+eax]`), which is a count
number. The function is count-fragile, so the form waits for a backed payment (the flag's DWARF is const_value 0).
`CEventGunAimedAt::TakesPriorityOver` has two inlined copies and one called copy on PC, so it needs three or more call
sites, and libGTASA's single copy has real rows (not line 0). In `World.cpp`'s two sector-list searches, PC calls
`Magnitude2D`, and `if (Dist2D) Diff.z = 0;` with a `Magnitude` can't give that call. Notes whose premise isn't a form
(inline copies, statics, CRGBA constructors, PC-only stores, CSE'd locals PC reads again) were left word for word. The
table is `~/.cache/gtasa-pc/fm/rvs-result.txt`.

aud38 (#3993) re-spliced `CWeather::Update` in both senses with the same shape. In every form that gives libGTASA's
code, the select's register holds the negation, so the register can't show the sense. PC's sense (`= false;`, then `=
true;` in the `if`) gives libGTASA's code and its list, const 0 over [+0xc74,+0xca8) then const 1. The negated sense
in the same shape (`= true; ... = false;`, with `!b` or `b == false` where it's read) gives the same code with the
list inverted. The negated forms that keep libGTASA's list order (`A == NULL || B != CLIMB`, `!(A && B)`) give
`cmp`/`bne` code and a 0x36-byte list. So only PC's sense gives both, and the constant order of the list, not the
register, is what to compare.
