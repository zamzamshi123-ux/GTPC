# The count is C1XX's symbol serial: a precompiled header keeps it, and Android's headers can't give the original's

Family: locals

**Symptom:** a body moved into its class's header (#3045, #3051, #3053, #3382) breaks one of the count-fragile
functions (docs/decompiling.md#count-fragile-functions), and it looks as if the original's headers or its precompiled
header must have numbered symbols some other way. They didn't. cnt measured this on 4ff8aa09e with scratch
compiles through `il-dump.py`'s logging `CL.EXE`, reading the number of a global declared after each construct.

- **The number** is one serial counter per translation unit in the front end (C1XX.DLL 13.00.9466). Every symbol it
  creates takes the next value when it's created. That's the value C2 keys its 64-bucket table of constant temporaries
  by (11-12-1507, 11-15-1541). Nothing else feeds that table: the constants' keys are their values.
- **What a symbol is.** Each item below is the cost in numbers, from a declaration's difference:
  - a `typedef` 1;
  - an `extern` 1;
  - a function declared with no body 1, plus 1 per parameter, named or not; a default argument adds nothing;
  - an enum type 1, plus 1 per enumerator;
  - an empty `class` 7. That's the class, plus the special members the front end declares for it: a declared
    constructor stands in for the default one (`class CK { int a; CK(); CK(int); }` is 10);
  - each data member 1, and a static data member 2;
  - a member function with no body 1 plus its parameters;
  - a one-line in-class body 3 (an `if` in it 1 more);
  - a class with a virtual destructor and one virtual function 16;
  - a forward declaration of a new class 1, and of one already declared 0;
  - a class template defined 5, and its first instance 11 more;
  - a string literal 1, where it's first used;
  - a file `#include`d for the first time 1, even an empty one.

  These cost 0: a header that's already been included (include guard or `#pragma once`), a `#define`, comments and line
  numbers. `rwcore.h` with the CRT under it is 4,942 of the 103,699 numbers ahead of Camera.cpp's `TheText`. The other
  ~98,700 come from our game headers.
- **A precompiled header doesn't change the numbering.** `/Yc` stores the counter with the header's symbols, and `/Yu`
  goes on from it. A unit built with `h.h` in a PCH gets the same numbers for every later symbol as one that includes
  `h.h` in the same place. That holds with `h.h` 8 symbols bigger too (scratch `t2.cpp`: 296/297/299/300, and 304/305/307/308
  with the addition, for both builds). So the original's PCH moved the count in two ways only: it brought its headers in
  ahead of each unit's own includes, and it brought in headers a unit didn't include itself. Neither detaches a unit from
  its headers. A PCH holding the common headers would make every fragile unit follow every header in it. PedGroup's
  5f8180, with its single bucket (11-15-1541), would then constrain every header change in the PCH. That's worse than
  now, where only a unit's own headers reach it.
- **The original's headers aren't recoverable to the 1-in-64 needed.** For Camera.cpp's and Stats.cpp's compile units,
  cnt compared libGTASA's DWARF (llvm-dwarfdump of the unit at 0x9154e7 and 0xa4f4d7) with clang's DWARF of ours
  (`-g`, MSVC target, same sources). It compared each class's members and methods and each enum's names, for the types
  both define:
  - Camera's unit: Android has 123 more in controllerconfig.h (the mobile `widget_*` actions) and 114 in pad.h
    (touch, debug, rhythm, accelerometer, a few PC mouse calls). PostEffects.h has 43 more (mobile filters), and
    CTouchInterface, MobileSettings, RenderQueue, HID and RQVector are types ours has no counterpart for.
  - Stats' unit: Android has 99 more in cheat.h (mobile and xbox cheats).

  The PC-plausible rest is a few tens of declarations per unit, scattered over many headers. Two examples: CRect's
  `Width`/`Height`, and CPad's body-less mouse `JustUp`s. That's the pool agents already pay from (hd70, inl). Adopting
  Android's headers wholesale would add thousands of numbers that the PC original didn't have. The original's absolute
  count also included whatever its SDK and RW headers held. Only its value mod 64 at each key symbol can be read, from the
  fragile functions themselves.

**Try:** don't look for a numbering rule or a global setting that frees these functions. There is none: the count is the
total of what a unit declares ahead of the key symbol. `tools/count-windows.py` maps every fragile function's window in
one run (about 13 minutes for shifts -16 to +15, two try-funcs at a time). On 4ff8aa09e the windows were:
- 5f8180 -4..+1;
- 51a740 -1..+1 and +6..+15;
- 52fe10 0, ±2 and +4..+15;
- 55a780 -3..0, +3, +6, +7 and +9..+11;
- 4e6f60 -5..+3;
- the rest at least ±9.

A header edit is a shift only for the symbols after it. Check its result with try-func: #3045's GetVehicleMouseLook in
Pad.h, plus Android's four body-less mouse `JustUp`s, is +6 in Pad.h, and the only net that kept all four Camera.cpp
functions was +6. 51b850 also follows something ahead of Pad.h, so the top-of-file map's +8..+15 for it didn't hold
there. List which fragile units read a header (they're the only ones it can move: Pad.h reaches Camera, ControllerConfig,
Stats, Init_overlay and train), then pay inside the windows of all of them at once.
