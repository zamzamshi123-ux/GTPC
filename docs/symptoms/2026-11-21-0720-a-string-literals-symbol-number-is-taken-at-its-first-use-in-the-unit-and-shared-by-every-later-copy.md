# A string literal's symbol number is taken at its first use in the unit, and every later copy shares it

Family: locals

**Symptom:** a count-fragile function's key is a string literal, as `"BUSTED"` is `CCam::ProcessArrestCamOne`'s (518500),
and you need to know what moves its number mod 64 (docs/symptoms/2026-11-12-1349-*). Measured with the logging
compiler on 25 small units (crB's `lc.py`, build flags, no precompiled header), reading the literal's `key=` in the
constant-temporary rows:
- It's numbered where its text first occurs in the unit. Everything ahead of that point counts: earlier
  declarations, the function's own parameters, locals declared above the statement (two unused locals +2, the same two
  after it 0), and statements above it (`if (x) gA = 1;` +1, with an `else` +2). Nothing after it counts.
- Every later use of the same text, after string concatenation (`"BUS" "TED"` is `"BUSTED"`), takes the first use's
  number. That holds in a later function, after five more declarations (0 moved), and when the first use is a free
  `inline` function's body that nothing calls, an inline member's body (numbered at the class's end), or an inline
  member defined outside its class. Repeats cost nothing.
- `sizeof("BUSTED")` doesn't create it. A file-scope `const char *const s = "BUSTED";` numbers the literal at the
  initialiser, and `f` reads it as the literal. A file-scope or local `static const char s[] = "BUSTED";` makes the key
  `s`'s number. A macro (`#define KEY "BUSTED"`) changes nothing.
- Used twice in one function, the literal's temporary shows `refs=2` instead of 0. It then isn't one of the refs=0
  constants whose release order the windows follow (crB, #3525).
- At ProcessArrestCamOne's statement, Android's `= NULL` initialisers on the two pointers, `FindPlayerPed(-1)` for the
  default argument and `IsPlayer() == true` each cost 0. PC's extra `else pHandyPedPointer = NULL;` costs 1.

**Try:** to move a literal key, change what comes ahead of its first use. Its spelling can't move it unless you invent
a variable. A header inline that already uses the same text pins the number where that header is read, and nothing
in the .cpp can move it then. For ProcessArrestCamOne nothing else is backed. `"BUSTED"` occurs nowhere else in
Camera.cpp's unit, and Android's text (Camera.cpp:5757, its own draft) has the literal in that block. libGTASA's DWARF
puts `pText` in that block's lexical scope (7190) and the locals at 7105-7119 as ours are, and it has no variable for
the key. Data and units: `~/.cache/gtasa-pc/research/crR/lit*/` (zsrv's machine).
