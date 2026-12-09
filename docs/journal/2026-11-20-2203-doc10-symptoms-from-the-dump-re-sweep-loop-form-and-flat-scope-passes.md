# 2026-11-20: symptoms from the dump, re-sweep, loop-form and flat-scope passes (doc10)

**Done:** went through the rules the evening's passes wrote down after doc9 (#3614): pay7 (no PR), dmp #3623, rsw2
#3624, dmp2 #3625, lpf #3628 and nst2 #3630. What they did, in short:

- **pay7** measured the four blocked header moves again. World.h, door.h and Vehicle.h fitted with no payment on
  50150e53f, then #3617 (Camera.cpp's .bss in the original's order) took Camera's room to -8..0 and each needs +54..63.
- **dmp** re-ran the DWARF and row passes tree-wide on current main from the dump: 23 loop counters declared before
  their loops that lps missed, and Radar's ChangeBlipScale split.
- **rsw2** re-ran all five comparisons: 42 new scope items, all left behind by the day's merges; CalcTotalTime's
  counters, CreateAssociations, ConstructPedModel and ControlSubTask landed; rsw's dead-store delta bug fixed.
- **dmp2** took dmp's leads: 27 more counters in held files, nine scope moves, TaskCollisionResponse's no-location
  locals.
- **lpf** re-ran the loop-form sweep with a fixed step search: ten `for`s became libGTASA's `while`s.
- **nst2** took dmp2's "ours in a block, libGTASA's at function scope" list: 21 flat early returns, eight declarations
  before blocks, three structure fixes and lpf's two leads.

New files:

- flow: [a DWARF function-scope local with depth-1 rows is a flat early return](../symptoms/2026-11-20-2155-r15c-keeps-androids-nested-blocks-so-a-dwarf-function-scope-local-with-depth-1-rows-is-a-flat-early-return.md) (dmp2, nst2),
  [inlined call lines fix a condition's grouping](../symptoms/2026-11-20-2200-inlined-call-lines-fix-a-conditions-line-grouping-even-when-llvm-reorders-the-tests.md) (nst2);
- loops: [a `for`-init counter's block when the loop is the whole body](../symptoms/2026-11-20-2154-a-for-init-counter-gets-its-own-block-even-when-the-loop-is-the-whole-body-and-the-dwarf-dump-finds-the-loops-line-diff-cant-map.md) (dmp, dmp2),
  [a `while` header's columns under a strength-reduced stride](../symptoms/2026-11-20-2158-a-while-headers-columns-fix-the-loop-form-even-under-a-strength-reduced-stride-and-the-step-search-runs-to-the-loops-next-statement.md) (lpf, nst2),
  [cl chose `while (--i >= 0)`](../symptoms/2026-11-20-2200-cl-chose-while-minus-minus-i-ge-0-where-r15c-gives-androids-while-i-minus-minus-gt-0-the-same-code-and-rows.md) (nst2);
- locals: [two counters' location lists say which loop each drives](../symptoms/2026-11-20-2158-two-loop-counters-location-lists-say-which-loop-each-one-drives.md) (rsw2);
- calls: [no inlined `CVector(float, float, float)` record means member stores](../symptoms/2026-11-20-2158-no-inlined-cvector-float-float-float-record-in-a-function-means-its-vector-was-set-member-by-member.md) (dmp2);
- tools: [Camera.cpp's window follows its own .bss placement](../symptoms/2026-11-20-2153-camera-cpps-count-window-follows-its-own-bss-placement-so-a-free-header-fit-can-vanish-within-the-hour.md) (pay7),
  [a re-sweep after merges finds residues, and rsw's dead-store delta](../symptoms/2026-11-20-2202-after-a-wave-of-merges-a-re-sweep-mostly-finds-what-earlier-fixes-left-behind-and-rsws-delta-missed-csweeps-dead-stores.md) (rsw2).

Left out as already written: a macro call's row at the macro name's column (11-20-1524, 11-19-1233) and the
`== NULL`/`!x` load column (11-20-1705); nst2's examples of both are cited in the flat early-return file.

**Learned:** most of the evening's gains came from re-running an old pass a different way, not from new evidence. dmp
found 50 loop counters lps's scope check had skipped because it keyed on line-diff's header mapping, lpf found five loops
lps's step search had misread or stopped short of, and rsw2 found that the earlier "new dead store" counts had never subtracted
the csweep runs. A pass's misses are worth a second look once its kit has moved on. pay7's result is the other side of
it: a measurement on main is good only until the next data-placement PR lands in a fragile unit.
