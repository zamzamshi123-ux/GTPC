# Accessors nothing calls, whose copies sit in their class's run, are header inline copies: write them in class and call them

Family: calls

**Symptom:** a `.cpp` defines small member functions out of line (Pad.cpp had nine CPad accessors:
RightStickJustMoved, LeftShoulder1Down, LeftShoulder2JustDown/Up, RightShoulder2JustUp, DPadUp/DownJustUp,
SelectJustDown and ButtonSquareJustDown), they match, and LINK 7 still has the unit's copies out of the original's
order around them (Pad.obj 7). It's the shape of
[11-27-1141](2026-11-27-1141-an-own-stub-among-the-originals-inline-copies-is-a-header-inline-copy-not-a-precompiled-merge.md)'s
stubs, but with bodies, and each looks like an ordinary function until you count its callers.

**Try:** check three things before treating them as functions.
- **Callers in the exe.** pad scanned the built exe's E8/E9 targets: only RightStickJustMoved is called, by
  GetAccelerateJustDown's tail jump (540479 to 53ed90). The other eight have no caller. A tail jump isn't evidence of an
  out-of-line function: the same switch's `case 1` tail-jumps (540474, `jmp 4d59e0`) to ButtonCrossJustDown, an in-class
  inline on main and in Android (aud113), so cl 13 leaves in-class inlines uninlined at those arms.
- **The other binary.** libGTASA defines none of the nine (no definition, no `DW_AT_specification`, no
  `DW_TAG_inlined_subroutine`, nothing in either `.dynsym`) and declares eight in CPad at libGTASA's Pad.h:508-540;
  RightStickJustMoved is PC-only. Mobile's Pad.cpp input functions are touch rewrites, so they say nothing of the calls.
- **The run.** aud113 decoded the original's 53ed90-53ef60 by CControllerState field offset (+0x30 is OldState) and
  jump kind: one run in CPad declaration order, the nine interleaved with the class's other copies, at libGTASA's
  decl_lines 508, 511, 513, 514, 515, 518, 520, 521, 522, 523, 524, 537, 540, 542, 546, strictly increasing.

All three say header inline copies: cl 13 writes a copy of every inline a unit calls, inlined or not, at its place in
the class. #4274 (pad) made the nine in-class bodies (main's Pad.h:232-234 and :272-305) and had Pad.cpp's functions call
them where they had written the bodies out: `return LeftShoulder1Down();` in GetDisplayVitalStats (Pad.cpp:1243), the
calls in CycleCameraModeUpJustDown, Next/LastStationJustUp, CycleWeaponLeftJustDown, ShiftTargetLeftJustDown and
JumpJustDown, and two `if`s in GetLookLeft/Right. The `||` form of those two (`if (LeftShoulder2JustDown() ||
RightShoulder2JustUp()) return false;`) differs by 24 bytes in both functions, first at +9 (aud113), and two early
returns are the file's own idiom. Seven DPad/Button JustDown inlines moved to their DWARF places with them. Pad.obj
7 → 0, gamelogic 3 → 2, seq3 510 → 502 on 7d3a8cb58, 7 pairs fixed and 0 reversed, all 16 Pad.obj copies at the
original's addresses (53ed90 to 53ef60, then CControllerState::Clear 53ef80). LeftShoulder1Down's call is the weakest:
nothing shows the original's GetDisplayVitalStats called it, but it's the one Pad.cpp function that reads
LeftShoulder1 that way, and the 53edb0 copy can come from nowhere else.

- **Price it, then pay it in the same span.** The bodies cost +19 symbols ahead of the keys of Camera, Stats,
  ControllerConfig and train (il-dump, pad's `kit/price.py`), where Camera (-12..+0) and Stats (-8..+0) have no upward
  room. #4274 paid it in Pad.h's own span by removing 19 body-less declarations, 16 from #3507 and 3 from #3528, so the
  count is unchanged in all five units and no room moved (intermediate shifts only inside Pad.h's numbering).
- **Say what the payment is.** libGTASA's DWARF declares all 19 in CPad (libGTASA's Pad.h:451, 500-506, 509, 516, 525,
  527, 529, 530, 535, 536, 538, 541, 543, 547) and Android's Pad.h has them, body-less, since 2026-10-19. No row,
  standalone copy or use in PC traces any of them. They're siblings of the nine in the same one-line cadence, so
  probably unused one-line inlines in the original: removing them moves our header away from its text (aud113, #3750
  7225061283). That's a count payment under the 2026-11-23 rule, resting on sum6's open q6 in substance: if
  DWARF-declared members must stay, the 19 come back at about +19 in those units. Pad.h:236-241 and :272-280 name the
  DWARF lines.
- A name to check: functions.csv's 53ee00 label `CPad__LeftShoulder1JustUp` is LeftShoulder2JustUp's bytes (it reads
  +0x0a/+0x3a with jne/je; aud113). config is the maintainer's.
