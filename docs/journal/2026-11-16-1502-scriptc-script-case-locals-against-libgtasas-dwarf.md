# 2026-11-16: scriptc, the script handlers' case-block locals against libGTASA's DWARF

**Done:** #2841's lead was that libGTASA's DWARF declares a const local in each script `case` block for every
ScriptParams read Android's text drops. I checked it against the four script handlers with a FAKEMATCH tag. None of the
script files has a draft. For each handler I compared `tools/locals.py` with our text both ways: DWARF locals our text
lacks, and locals in our text the DWARF lacks.

- `ProcessCommands1500To1599` (490db0) changed, and stays exact:
  - Case 1542 swapped MinX/MaxX and MinY/MaxY through a `float temp_swap` that the DWARF doesn't list. It now uses
    `temp_float` (4034), as Android does. cl keeps the swap on the x87 stack either way.
  - Case 1582 wrote GetStatus's result straight into ScriptParams[0]. It now has the DWARF's
    `const int iTaskStatus` (6061, in r0 at the call's result), stored and then overwritten when it's -1. Android's
    ternary over iTaskStatus isn't exact, since the asm stores before the test.
  - Two things were tried and left out. Case 1547's else arm for `iDecisionMakerIndex = -1` (the DWARF's -1 range
    starts in the out-of-line else, not at the declaration) gives 11 more bytes. #2814's TempID is still 154/155
    bytes off with the two changes in, so its tag stays.
- `ProcessCommands0To99` (465e60, #1118), `ProcessCommands1100To1199` (48a320, #2448) and `ProcessCommands1200To1299`
  (48b590, #2351) have no const ScriptParams locals in their DWARF case blocks, and our text has every DWARF local they
  have, apart from mobile-only code. Their tags don't come from a missing case local.

**Learned:**

- Android's text already declares nearly all of the DWARF's case-block consts. Across all 27 ProcessCommands handlers,
  only two consts that have a location are missing from our text: 490db0's iTaskStatus (done here) and 47d210's
  `const int iSeat = ScriptParams[3];` (3832), which is untagged and wasn't touched. Every other missing DWARF local
  belongs to an inlined helper, is mobile-only (widgets, mission replay, scaling) or has no location.
- 481300 (`ProcessCommands800To899`) also has an untagged `temp_swap` the DWARF lacks. Its comment backs a second
  frame slot with the asm, but the name is ours.

**Next:** 47d210's iSeat, and 481300's temp_swap against temp_float.
