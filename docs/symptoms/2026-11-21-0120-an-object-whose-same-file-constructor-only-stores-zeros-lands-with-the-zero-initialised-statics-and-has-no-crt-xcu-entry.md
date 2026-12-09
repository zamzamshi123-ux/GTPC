# An object whose same-file constructor only stores zeros lands with the zero-initialised statics and has no `.CRT$XCU` entry

Family: data

**Symptom:** a file defines class objects whose class has an out-of-line constructor, and the original's `.CRT$XCU`
for the file has no initialiser for them (only the header constants' and the file's real constructed globals'), so
they look as if they can't be the file's definitions, or would add an initialiser if defined.

**Try:** define them plainly, in Android's order. When the constructor is in the same file and only stores zeros,
cl 13 folds it: no dynamic initialiser, and the objects come out as plain zeros in `.bss`, with the zero-initialised
statics in definition order, ahead of the header constants. dat10 (#3635) found it for user.cpp's
`CUserDisplay::PlaceName` and `CurrentVehicle` (constructors at 571f10 and 572030, which nothing calls; `.CRT$XCU`
stays the six header constants,
[journal](../journal/2026-11-20-2230-dat10-user-weather-taskplayer.md)). datB (#3642) found the same for Pad.cpp's three
`CMouseControllerState`s (b73404-b73440), which follow the four `= false` bools and need no change:

```cpp
bool8 CPad::m_bMapPadOneToPadTwo = false;
...
bool8 CPad::bSniperAllowMovement = false;
...
// Android's (Pad.cpp:78-81)
CMouseControllerState CPad::PCTempMouseControllerState;
CMouseControllerState CPad::NewMouseControllerState;
CMouseControllerState CPad::OldMouseControllerState;
CPad Pads[MAX_PADS];
```

The file's `.CRT$XCU` stays seven, the header constants and `Pads`. A constructor that stores other values folds
into `.data` instead, after the plain initialised globals
([11-20-2142](2026-11-20-2142-a-files-data-is-in-the-dwarfs-declaration-line-order-and-folded-constructors-come-last.md)).

**An empty inline constructor (datU, #3646):** the same holds when the class's constructor is an empty inline,
`CColPoint() {}` (ColPoint.h): a file-scope array of it gets no `.CRT$XCU` entry and is plain zeros in `.bss`. World.cpp
defines Android's two arrays, and its initialisers stay the 12 it had:

```cpp
CPtrListDoubleLink CWorld::ms_listObjectsWithControlCode;
CColPoint CWorld::m_aTempColPts[32];
...
CColPoint gaTempSphereColPoints[32];
```

They come right after the file's dynamically initialised statics (`ms_listObjectsWithControlCode` ends at b9acd0), in
definition order: `m_aTempColPts` at b9acd0, `gaTempSphereColPoints` at b9b250, the original's layout
([journal](../journal/2026-11-21-0115-datU-world-colpoints-and-the-unknown-owners.md)). Both are defined after those
statics in World.cpp too, so this case doesn't show whether a folded array defined ahead of them would still come
after them.
