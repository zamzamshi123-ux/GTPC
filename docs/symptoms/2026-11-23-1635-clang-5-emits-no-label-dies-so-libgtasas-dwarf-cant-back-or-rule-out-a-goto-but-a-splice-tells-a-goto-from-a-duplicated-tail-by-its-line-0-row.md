# clang 5 emits no label DIEs, so libGTASA's DWARF can't back or rule out a goto, but a splice tells a goto from a duplicated tail by its line-0 row

Family: flow

**Symptom:** our text has a `goto` and its label, or Android's has one that ours lacks. You look in libGTASA's DWARF for
the label, to back it, rule it out or take its name, and find nothing.

**Try:** don't look there. libGTASA has no labels in its DWARF: `llvm-dwarfdump --debug-info` finds 0 `DW_TAG_label`
in the whole library. Its 730 C++ units were built by Android clang 5.0 (`DW_AT_producer` "based on LLVM 5.0.300080"),
and LLVM emits label DIEs only from LLVM 8 on. lbl (#3954) compiled a test `goto found; ... found:` with r15c and
libGTASA's flags, and that has none either. So the DWARF can't show where the original had a label or what it was
called. lbl compared each of our gotos with Android's from-binary text instead. Our game code has 14 labels, and
Android has 9 game labels, 4 in RW twins and 1 in nv_event (lists in `~/.cache/gtasa-pc/fm/lbl/`). The differences were
settled by libGTASA's rows and PC's bytes:

- **A splice tells a goto from a duplicated tail.** In `CTaskSimplePlayerOnFoot::ProcessPlayerWeapon` (6859a0), our
  arm ends `goto SET_LAST;`, and Android's arm has `m_lastLookAtEntity = currTarget; return;`. lbl spliced each form
  into Android's file, and both give libGTASA's 5364 bytes. The two copies of Android's store merge into one store row
  on line 0 (`TaskPlayer_android.cpp:0:22`). The goto's single store keeps its real line (`TaskPlayer_goto.cpp:730:24`),
  and so does libGTASA's: `str.w r5, [r11, #0x30]` is on 895:21, the `=` one tab in. So the goto is backed, and its
  comment says so (TaskPlayer.cpp:747-750, label at 869). Android's form is also 3 bytes longer under cl. Merged
  identical tails show the same way for calls
  ([11-20-1048](2026-11-20-1048-a-tail-call-on-line-0-is-two-calls-merged-and-x-equals-call-return-x-keeps-the-epilogue-on-the-return-row.md)).
- **PC's bytes can rule out a label form of Android's (RV).** In `CEventDamage::ComputeDeathAnim` (4b3a60), Android
  has the shotguns' `= 1.0f;` falling into DESERT_EAGLE's `+= 1.0f; goto Gun;`. PC stores each value directly:
  `mov dword [esp+0x10], 0x3f800000` at 4b3d00 and `0x40000000` at 4b3d0a. Under cl, Android's form adds an
  fld/fadd/fstp and is 14 bytes longer (Events.cpp:1821-1836). In `CFileLoader::LoadScene` (5b8700), Android has
  `case LOADING_IGNORE: goto done;`, which puts that case in the jump table. PC's table starts at LOADING_INSTANCES
  (`lea ecx, [esi-2]` at 5b8916), and IGNORE is tested after the switch (`cmp esi, 1` at 5b8a09). Android's form is
  105 bytes off (FileLoader_overlay.cpp:2622-2625). aud36 (#3969) re-ran that trial and got the same: 5b8700 is 105
  bytes off from +0x2e, 0x3c0 bytes against 0x3d0.
- **PC-only code has no evidence either way.** `RestorePedAnimations` (45b4d0, replay.cpp) has no libGTASA copy, so
  nothing backed its `goto partial;`, which came from #1069's by-offset draft. lbl replaced it with `else pAnim =
  NULL;`, which gives the same bytes because cl threads the NULL into the `if (pAnim)` test (replay.cpp:298). That form
  is no better backed than the goto, but it has no label. lbl had found no Steam pair. aud36 (#3969) found Steam's
  copy by hand at 45fb50, next to the pair of 45b730 (Steam's 45fdc0), and VC10 gives Steam's bytes for both forms. So
  even that weak evidence can't choose, and the change stays.

The labels ours shares with Android's from-binary text (carctrl `FoundNewNode`, pathfind `FoundNode`, Physical
`ShiftDone`, PopCycle `TryAgain`, PostEffects `manualSpeed`, TaskPlayer `LOOK_AT`, Events `Melee`, and the RW twins'
`failed`, `partitioned`, `nextAttempt` and `found`) rest on that text. With no label DIEs there are no DWARF names to
rename labels to.
