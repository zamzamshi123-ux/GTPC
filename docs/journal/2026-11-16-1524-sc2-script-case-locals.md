# 2026-11-16: sc2, 47d210's iSeat from libGTASA's DWARF; 481300's temp_swap tagged

**Done.** These are the two script leads #2858 left. `CRunningScript::ProcessCommands400To499` (47d210) now has the
DWARF's `const int iSeat = ScriptParams[3]` (line 3832, held in r1) in case 456 (CREATE_CHAR_AS_PASSENGER). It still
matches. `CRunningScript::ProcessCommands800To899` (481300) keeps its `temp_swap`, which is now tagged FAKEMATCH (#2387).

**Learned.**
- **47d210:** Android's `if (iSeat >= 0) ... else iTargetDoor = 0;` makes the function 1 byte longer. The original zeroes
  iTargetDoor (`xor eax, eax`) between loading ScriptParams[3] and testing it, which is what an initialiser on the
  declaration gives. So the form that matches is `int iTargetDoor = 0;` followed by the DWARF's iSeat. libGTASA's line
  table leaves the `movs r2, #0` on line 0, so it can't say whether the zero was an initialiser or an else arm.
- **481300:** the DWARF lists no local besides temp_float that could hold 825's and 854's swaps. The only other locals
  are case-block ones that have nothing to do with a swap. With Android's temp_float, the swap's store goes to
  temp_float's slot ([esp+38h] where the original has [esp+3Ch]), and 203 bytes differ from +602. So the invented local
  stays, now tagged.

**Next.** Android's text already declares every other script case const, so this lead is used up.
