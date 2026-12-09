# 2026-11-23: fmo2, CheckForThreshold's two-step test, ComputeDeadPedResponse's switch, and the switch/local tags fmo, fmt and fmv didn't reach

**Job:** fmo's two leads (CEventHandler::ComputeDeadPedResponse's untagged `switch (iTaskType)`, CStats::CheckForThreshold's
#3489 tag), then open FAKEMATCH tags anywhere whose reasoning rests on a switch, on whether a local is assigned, on
if/else-if structure, on a mixed-type comparison's operand order or on merged stores.

## Notes as I go

### CStats::CheckForThreshold (5595f0), #3489: LANDED

The tag kept an `||` with `valid_new_value = true;` in the arm because Android's early return is 40 bytes off under cl
13, and libGTASA's three DIEs of valid_new_value are `DW_AT_const_value (0)`. fmo looked for a single-return form that
never assigns it. It needn't be unassigned: clang 5 drops the stores' dbg.values when jump threading folds a two-step
test into the store's block. This text

    bool8 valid_new_value = false;
    if (new_value > *stored_value + 40.0f)
        valid_new_value = true;
    else if (new_value < *stored_value - 40.0f)
        valid_new_value = true;
    if (valid_new_value)
        *stored_value = new_value;
    return valid_new_value;

gives under r15c (line-diff `--text`, `--keep`) libGTASA's 17 instructions exactly, const 0 in all three DIEs (the
function and its two inlined copies at 1821 and 1832), one epilogue row on the return (libGTASA's 1732:2; Android's two
returns put r15c's on the `}`, and a `return false;` or a `const` valid_new_value doesn't change that), and the second
test's row two lines after the first's (1723, 1725). Two plain ifs give other code (an `orrs` of two flags). The ours
`||` form, either store order, gives a 0-then-1 location list.

The columns give the operand order: 1723 has three (the test at :6, the load of `*stored_value` at :18, the add at
:31), which `new_value > *stored_value + 40.0f` gives at :6/:18/:32 and Android's order at :6/:20. 1725's subtract
is at :32, which new_value first gives with the `if` starting its line at depth 1 (the `else` above it); Android's
order gives :25 there. cl 13 gives PC's bytes in either order (whole file, 60 matching; T), so the columns pick. Tag
gone, comment in place.

### CEventHandler::ComputeDeadPedResponse (4b9470), the task-type switch: an RV note

libGTASA's dispatch row is 4026:6: line-diff reads it as 3 characters past the keyword's column at depth 2 (an `if(` in
this file's spacing), where r15c puts a switch's row on the keyword. So mobile's text is an if chain that clang turned
into its switch tree. PC's dispatch is `cmp eax, 0x258; jg; je; cmp eax, 0xc8; je; cmp eax, 0x1ab; jne`, a tree split
at 600: cl 13's switch. An if chain in Android's case order tests 0xc8, 0x38f, ... in written order under cl 13 (184
bytes off), and no written order of equality tests gives a `jg`. PC's code excludes mobile's form: a plain RV note on
the switch, no tag.

### CTaskSimpleIKChain::ProcessPed (633c80), #2515: LANDED

The tag read the m_endTime test's two columns (5207:6 and :10) as Android's `m_endTime = m_time; if (m_time != -1)
m_endTime += currTime;`. Two things say otherwise:
- libGTASA's block-local currTime is declared on 5206 (DWARF, with its inlined GetTimeInMilliseconds there), so the
  test is on the very next line: there's no line for Android's store between them. r15c gives Android's text rows on
  two lines (m_time's load on the store's line, :15, then the test's), which line-diff joins for the comparison.
- Our if/else, compiled under r15c with this file's tab spacing, gives the test one column (:6, `m_time` starts the
  condition). With the constant first, `if(-1 == m_time)`, it gives two, :6 and :12 (:10 with the original's
  `-1==m_time`). The code is libGTASA's 125 instructions for every form tried (Android's, both if/else orders, the
  constant arm).
cl 13 gives PC's bytes for `if (-1 == m_time) m_endTime = m_time; else m_endTime = m_time + currTime;` and for the
same with `m_endTime = -1;` (whole file 0 failed; a T note naming it), but not for the arms the other way round
(`if (-1 != m_time)` first: 296 bytes off, and two more functions differ). Tag gone.

### Read, not changed

- CAEAmbienceTrackManager::UpdateAmbienceTrackAndVolume (4d6e60, #3489, bFadeOut): the reverse of CheckForThreshold.
  libGTASA's list is =0 over [39102c, 39135a) and =1 after (the =1 starts in the riots block at 628, a layout
  position, not the Sandstorm arm's); ours (the store after the area test) gives const 0 under r15c, Android's (ahead
  of it) the =0 =1. Those are the arm's only two plain places, and cl needs ours (1448 bytes). Tag stays.
- CStats::GetFatAndMuscleModifier (559af0, #3818, FIGHT_SPEED's return): JUMP_SPEED's and FIGHT_SPEED's clamps have
  no rows in libGTASA (41c036 is one tail at line 0 for both, then a branch to the shared clamp), so clang merged two
  identical `if (fModifier < 0.8f) fModifier = 0.8f; break;` tails, and the one epilogue row (3042:2) rules the return
  out, as the tag says. No new form.
- CEventGunShot / CEventAcquaintancePed::TakesPriorityOver (#3464): PC's code is `test bl, bl; je` to a `xor al, al`
  return, and `test al, al; sete al` in the other; libGTASA's row (the `&&` at :16) is on an `if(` line. Nothing new
  to try past #3403's 12 forms.
- CWanted::Update (562c90, #3489, bNothingMoved): PC's block has two printf calls mobile lacks, so mobile's text
  differs there; libGTASA's bEmptySlot is const 0 though the loop sets it (another dropped dbg.value). No form tried.

## Learned

- A `DW_AT_const_value` on a flag doesn't prove it's never assigned. Clang 5 drops the dbg.values of stores in blocks
  that jump threading folds away: CheckForThreshold's `else if` arms both set valid_new_value and its DIEs are const 0,
  and CWanted::Update's bEmptySlot (set in its loop) is const 0 too. Compile the candidates before calling a const
  DIE "never assigned".
- Clang puts a function's epilogue rows on the `}` when it has more than one return statement (even if both return
  constants), and on the return when there's one. libGTASA's epilogue rows on a depth-1 `return` mean one return.
- A test line with a column for the condition and another a few characters on for a member's load is a constant
  first (`if(-1==m_time)`): with the member first, the load and the compare share the condition's column.
- When a tag reads a store and a test on one row, check the line before it: a declaration there (from the DWARF)
  leaves no line for the store.
- cl 13 never turns a chain of equality tests into a tree: a `jg`/`jl` between case compares in PC's code is a
  switch, whatever mobile's rows say.

## Next

- The const-DIE sites loc's sweep left out because Android's text shares them (#3489's body says it skipped those)
  are worth an r15c pass with two-step forms like CheckForThreshold's.
- player.cpp:406 (at 8fc5426d7) (#2515): Android's nested test matches the function, but the copies inlined later in
  player.cpp grow; untried here.
