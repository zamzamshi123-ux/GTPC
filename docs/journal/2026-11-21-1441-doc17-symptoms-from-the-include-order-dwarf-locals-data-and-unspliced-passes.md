# 2026-11-21: symptoms from the include-order, DWARF-locals, data and unspliced passes (doc17)

**Done:** went through the rules found since doc16 (#3699): pay10 #3698, rmt #3701, datJ #3702, nol3 #3703, rsw4
#3705, nol4 #3706, datK #3707 and spl (no PR), checking each claim against main at cb7024ad1 (source lines, data
rows, build.py) and lds8's #3709 where it applies one of them. crV (#3704) wrote its own file (`2026-11-21-1223-*`),
so it's extended here rather than repeated.

New files:

- locals: [in a parameterless function fnscope_noloc calls every no-location variable a static](../symptoms/2026-11-21-1433-in-a-parameterless-function-fnscope-noloc-calls-every-no-location-variable-a-static-so-split-them-by-die-order.md)
  (rmt, nol3, nol4; lds8's RenderWater statics);
- data: [an unread run between two units' data can be a libGTASA global nothing on PC reads](../symptoms/2026-11-21-1433-an-unread-run-between-two-units-data-can-be-a-libgtasa-global-that-nothing-on-pc-reads.md)
  (datJ's Shadows Colours, datK's Reds/Greens/Blues, DbgLineColour, g_protCheck and CBridge statics);
- tools: [a data row's size is its slot up to the next row](../symptoms/2026-11-21-1435-a-data-rows-size-is-its-slot-up-to-the-next-row-not-its-sections-size.md)
  (datK). This one says decompiling.md's "A row's size has to be the section's" is wrong;
- tools: [a function no sweep could splice is invisible to every re-sweep's new items](../symptoms/2026-11-21-1436-a-function-no-sweep-could-splice-is-invisible-to-every-re-sweeps-new-items-so-list-the-never-compared-ones-and-open-them-with-a-view-struct-prelude.md)
  (rsw4's CalcColoursForPoint, spl's coverage and view-struct preludes).

Extended rather than duplicated:

- 11-21-1223 (crV's header-constant initialisers): pay10's Stats.cpp kept its count window while the build differed
  by 31 bytes, and datK has added the Camera.h comment to the 12 units crV listed;
- 11-20-0715 (DIE order): the fnscope_noloc gap, pointing at the new locals file;
- 11-20-0716 (what a static costs): an unused static with no initialiser has no data either (nol4);
- 11-21-0118 (`.rdata` in definition order): class static const members in libGTASA's `.rodata`/DIE order, ints
  defined ahead of their uses (datJ's PedIntelligence block);
- 11-21-0836 (COMDAT literals): a value two units read is a `__real@` literal, not one unit's static (0.923f,
  0.0225f);
- 11-20-1318 (name swaps): TimeInt/TimeInt2, settled by where each location list starts relative to the `vdiv`'s row
  (rsw4).

**Learned:** two of the tools' assumptions were wrong in a way that only showed on a corner case. fnscope_noloc is
right for every function that has a parameter, and wrong for every one that has none. The data row size was
documented as the section's when build.py treats it as the slot. rmt found the first while re-checking an old scan's
results, and datK found the second when its build failed by 93078 bytes.

**Decided:** the rules that only restate a measurement of one PR stay in the journal rather than becoming files:
rmt found no open FAKEMATCH tag blocked by a count alone, and #3622 still needs -3..-11 or about +51 in Camera with
nothing backed.

**Next:** leads left by these passes. nol4: RenderWeaponPedsForPC's DWARF block at 563:17 suggests an early-out arm,
not backed by rows alone. rsw4: CalcColoursForPoint's inv255 (PC divides by 255.0f, libGTASA multiplies) and the
TimeFloat sum and SmogReduction nesting, which fit neither text. datK: 8a6161 FF (`CTheScripts::m_nMenuIndex`
needs a script.h declaration, +2 in PedGroup and Camera) and event.cpp's .bss c8cdbc. datJ: Camera's `.rdata` needs
`CAM_2PLAYER_*` above `TWOPLAYER_*` (+2 on every Camera key). spl: 619 functions are still unspliced.
