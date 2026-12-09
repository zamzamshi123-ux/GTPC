# libGTASA's DWARF can put a script command's address-passed local in an inner block where cl 13's frame needs it at the case's top

Family: locals

**Symptom:** in a `CRunningScript::ProcessCommands*` case, a local whose address goes to a call (an out-parameter, a
`Char` buffer) is declared at the top of the case's block. That is how
[11-13-1426](2026-11-13-1426-an-address-passed-locals-lifetime-starts-with-its-block.md) matched those frames. But
libGTASA's DWARF declares the local deeper, in an inner block or after the call that collects the parameters, and
Android's text agrees with the DWARF.

**Try:** keep the frame form, and tag it `FAKEMATCH (#3818)` with the DWARF's line and the cost. lds19 (#3946)
measured both of 11-13-1426's cases:

- `ProcessCommands2200To2299` (474900), `COMMAND_TASK_USE_CLOSEST_MAP_ATTRACTOR`: `pNearestEffect` and `pNearestEntity`
  are DIEs 636 and 637 in `vPos`'s block (vPos is 602), and the rows on those lines are the NULL stores, as in
  Android's `C2dEffect *pNearestEffect = NULL;`. Declared there, cl 13's frame changes and the function is 1232 bytes
  off from +17 (script12.cpp:280).
- `ProcessCommands2500To2599` (47a760), `COMMAND_CREATE_CAR_GENERATOR_WITH_PLATE`: `CustomPlateString` is DIE 606, in
  the inner block after the `CreateCarGenerator` call, where Android's text has it. Declared there, the function is 36
  bytes off from +17 (script13.cpp:682).

A plain local moved freely in the same command. lds19 moved `CarGeneratorIndex`, which has no initialiser and whose
address isn't taken, to the top of the inner block it was already in (DIE 585, ahead of NewX's 587;
script13.cpp:687), and the bytes stayed the same. r15c compiles Android's text for this command to libGTASA's bytes
and DWARF. In these frame-matched commands, the scope of an address-taken local reaches cl 13's frame, and a plain
local's place inside its own block doesn't. Elsewhere, moving a bare declaration has been free
([11-21-1958](2026-11-21-1958-reordering-plain-local-declarations-is-byte-neutral-under-cl-13-so-declare-where-the-dwarf-does-and-leave-the-assignment-in-place.md)).
So check every scope move in a script command with whole-file try-func before landing it. 11-13-1426's forms stay as
the match, but they aren't the original's text.

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA or Android contradicts needs no FAKEMATCH tag, and the tags here that rest only on that are
history. The evidence is still how to read what the original wrote.
