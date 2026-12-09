# 2026-11-15: idac1, when cl 13 makes a $T and when a locals-class number is held

**Question:** what in the source makes the front end create or keep a `$T`, and when is a symbol's c1 (locals-class)
number held or freed (#2513, #2532, #2553)?

**Done**
- C1XX.DLL in IDA (a copy, `/home/owner/.cache/gtasa-pc/ida/c1/`): there's no `$T` string in the front end or in C2.
  The front end's temporaries are `<allocate temp>` nodes (token 217 in its token-name table); the routine that makes
  them, the one that numbers them and the five that call them for source constructs are named in the copy, and listed
  in the NOTES.md there. A hook on that routine (a patched copy of the worktree's logging C1XX.DLL) printed each
  temporary's maker for ~60 one-construct test functions; the pool kit's sym/free hooks gave C2's numbers.
- Rule, front end (symptom 2026-11-15-0216-*): temporaries for a class result by value, an explicit `T(...)`, a
  one-argument conversion, a reference bound to a non-lvalue, and a class `?:`; dropped again when the class result
  initialises a variable or is returned; never shared. C2 numbers them, with the parameters and named locals, at their
  first use while it reads the function, before inlining, so they move every inliner site alike (this corrects the
  "numbered at the function's start" of #2297/#2532 for named locals: an unused one gets nothing, a late one is
  numbered late, which before the inliner comes to the same thing).
- Rule, inliner (symptom 2026-11-15-0217-*, C2 `1077287C`/`10772E40`): which arguments replace their parameters (and
  so free the number), which keep it for the rest of the function, when a return temporary is made (a member returned by
  value without conversion, or more than one return), callee locals, the free order and the nested "lend".
- 41da30 `CCarAI::UpdateCarAI`: the three windows #2553 measured hold only inline calls whose other natural forms
  change the code (m_pPedIntelligence 98 bytes, m_vecMoveSpeed 3380, FindSwitchDistanceClose at the 240 test 3315);
  GetModelIndex moves nothing (it widens an int16). A held-then-returned number round APPROACHPLAYER_CLOSE's
  GetPosition() copies would need them inside another inline callee, which the DWARF rules out. Still 8 bytes.
- 436540 `CCarCtrl::UpdateCarOnRails`: the 20 FindLinkPointer symbols are kept by the rule for any member-read
  CLinkAddress; the float SetMoveSpeed overload leaves the c1 deficit at 22, no Result makes it 20. Still a draft.

**Next**
- 41da30: any inline call that the original might have had in SLOWLY_DRIVE_TOWARDS_PLAYER_2's tests through
  APPROACHPLAYER_FARAWAY and in ESCORT_FARAWAY (a getter in place of a member read that compiles the same), with one
  fewer in APPROACHPLAYER_CLOSE's body; check each with the logging compiler's pool hooks (helpers in
  `/home/owner/.cache/gtasa-pc/ida/c1/kit/`) before try-func.
