# A prelude shim can reach only our body, our file or one function, and our definition header can be rewritten

Family: tools

**Symptom:** a line-diff or DWARF sweep (our text spliced into Android's file and compiled with r15c) can't compare a
function, as our body uses a name Android's file has in another form: `CPad::Mode`, a `GetTaskManager()` that returns a
reference where Android's returns a pointer, an object-like `RADTODEG` where other files have a function-like one,
PC's 8-bit `CMessages` calls, a `int32 fileId` where Android declares `u_native`. A `#define` across the whole prelude
breaks Android's own uses of the name later in the file, and the function stays uncomparable.

**Try:** give each shim the narrowest scope it needs (p3a #3524, p3b, p3c #3534; kits and READMEs in `fm/p3a`,
`fm/p3b`, `fm/p3c`):

- **Our body only.** Define the macro at the prelude's end and splice a postlude (`#line 1 "postlude"`) right after our
  body that `#undef`s it, so Android's rest of the file never sees it. With that, names Android uses can be shimmed:
  p3a's dispatch macros over `AddMessage*`, `PrintString`, `SetZoneName` and the rest cast PC's `char *` to
  `GxtChar *` (no code) only inside our function.
- **One function.** The driver (`kit/shim.py`) puts `#define PRELUDE_FN_<addr> 1` ahead of the prelude, next to
  `PRELUDE_FILE_<Android's file>`, so a shim can be per function:

  ```cpp
  #if defined(PRELUDE_FN_428990) || defined(PRELUDE_FN_44a830) || defined(PRELUDE_FN_56f8d0)
  #define GetTaskManager() GetTaskManager()[0]
  #endif
  ```

  p3a's `Mode` to `DisablePlayerControls` (the same `UInt16` width) is limited the same way to 26 functions.
- **Our file.** `#define PRELUDE_PC_<our .cpp's basename>` (p3b's `sweep.py`) scopes a shim to our file as
  `PRELUDE_FILE_` scopes it to Android's: the object-like `RADTODEG` of our Maths.h only in Ped, PlayerPed, Radar and
  script10.cpp, and `CMenuManager`'s PC-only `m_fieldNN` members only in the PC files that use them.
- **A signature of the same width.** Rewrite our definition header in the splice to Android's declared types
  (p3a's `mkrw.py`, lines `ADDR OURLINE<TAB>OLD<TAB>NEW`: `int32 fileId` to `u_native fileId`, `Bool8` returns to
  `bool`, `int CrimeType` to `eCrimeType`). Nothing after the function's name has a row, so the columns stay.

Check each new shim with `grep -rlw` against Android's src first (p3b), and keep the previously comparable functions as
an invariant (`kit/cmp.py`): p3a went from 3719 to 3897 comparable of the 7562 matched functions in Animation to
EventHandler (391 to 213 that don't compile) with all 3719 giving identical hunks; p3b from 5048 to 5142 of 9456 in
FrontEnd to win (445 to 349), 5048 identical. Lossy shims show in the columns: an added mobile argument (Android's
`Label = NULL`) is a `mov` on the call's row, and a dispatch macro round a `TheText.Get(...)` argument (itself a macro
in the prelude) moves that call to the dispatch macro's column, as
[11-19-1233](2026-11-19-1233-clang-puts-every-token-of-a-nested-macro-at-the-outermost-expansions-column.md) says, so
p3a kept the text shims to the 391 that failed. What still fails is mostly DirectSound and D3D9 code, `CMenuManager`'s
PC fields, mobile signatures, `EndianBuffer` save code and iterator loops. Forms landed through these preludes:
SteerAICarWithPhysicsTryingToBlockTarget_Stop's DWARF locals, IsStaticPlayerCarEntirelyInside's
`FindTaskActiveByType`, ProcessCommands800To899's six `GetColModel` (#3524), Fx_c::AddWheelSand and AddWheelDust's
one inlined `GetVehicleType` per test, DettachEntityFromEntity's unused `vecTemp*`, CPad::Initialise's setters and
ComputeDeathAnim without `nHitDir` (#3534).
