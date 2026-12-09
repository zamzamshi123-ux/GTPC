# 2026-11-13: FAKEMATCH retries, rest list B (fmy2)

**Done:** went through the 51 cleanup issues of nearmiss/fm-restB.tsv. Skipped those in units the open PRs touch (#2019:
Camera, Vehicle, Automobile, Weapon, Physical, Ropes, ...; #2063: script.cpp, pathfind.cpp, Camera.cpp), the pad and
symbol-number ones, the RenderWare ones retried under VC6 earlier today, and the "something compiled away" ones (#764,
#868, #1058, #614). Closed six:

- #1003 (LoadPedGroups 5bcfe0, LoadCarGroups 5bd1a0): Android's `char line[1024]` matches under /J (#2091), without the
  `(char *)` casts. The `<= ' '` test stays ahead of `!= '\0'`: that order is the original's, as ReadIniFile's (#2015).
- #719 (WindowRespondsToExplosion 71c1a0): the copy of Diff is made ahead of the magnitude and the branch; written
  inside the branch, cl leaves it there (68 bytes off), so the second vector is the original's.
- #851 (FindPositionOnTrackFromCoors 6f6cc0): only `^` gives `xor dl, al`
  ([symptom](../symptoms/2026-11-13-0042-xor-of-two-bools-is-a-caret-in-the-source.md)).
- #532 (StopCutsceneTrack 4dbe80, Service 4dbfb0): in a scratch unit, every switch over the three stream states compares
  in value order (-7, -6, -2) whatever its case order, default or type, and one over 0..3 is a range check; only the if
  chains give the original's compares (symptoms 2026-11-08-1940, 2026-11-09-1934).
- #1108 (SwitchMenuOnAndOff 576b70): a store both arms share is hoisted to between the compare and its jump, as in the
  original; one store before the `if` comes ahead of the compare, one after it gives a `sbb` select (symptom
  2026-11-09-1023).
- #1029 (CTaskComplexUseMobilePhone::CreateNextSubTask 634a60): cl re-zeroes a register for a redundant `= NULL` and never
  without one, so the original assigned it there.

**Learned:** a scratch unit (`try-func.py <file>` with no address, then `objdump`) settles "is this form the only one that
gives that instruction" in a minute, which is the evidence these tags lacked.

**Not closed, tried:** #1746 (seven forms: a flag set by the tests and checked once, Android's nesting with an inner
`return true`, `== NULL` early return without the else, `else if`, the bInVehicle tests turned round; 45-58 bytes);
#1212 (4ce220: Android's count after the if with pModelInfo/pHierarchy/pClump declared at the top or where assigned,
`++`, `!= NULL`, the two setters swapped, the count in the for's step; 3-53 bytes).

**Next:** #1082's index sign test, #877's propeller loop and #917's goto still have no natural form in sight.
