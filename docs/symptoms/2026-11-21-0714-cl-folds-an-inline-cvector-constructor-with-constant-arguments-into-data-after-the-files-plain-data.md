# cl folds an inline CVector constructor with constant arguments into .data, after the file's plain .data

Family: data

**Symptom:** a file's `.data` ends with a 12-byte vector of constants (three floats), after globals that the file
defines later in the text.

**Try:** define it as Android does, a `CVector` built with constant arguments, anywhere in the file. cl 13 folds the
inline constructor into a value, puts the object in `.data`, and writes the file's folded objects after its plain
`.data`, whatever the definition order. datG (#3679) placed two runs this way (#2746):

```cpp
// Heli.cpp: Android's, here (its Heli.cpp:59). ... a file's folded objects come after its plain .data:
// bPoliceHelisAllowed, fRotRamp, then this (8d3394)
CVector CAutomobile::vecHunterGunPos(0.0f, 4.8f, -1.3f);
bool CHeli::bPoliceHelisAllowed = true;
...
float fRotRamp = 1.03f;    // Android's Heli.cpp:815, defined later than the vector but laid out ahead of it
```

Heli.cpp's `.data` row (8d338c) grew from 1 byte to 20 to cover all three. Planes.cpp's `vecRCBaronGunPos(0.0f, 0.45f,
0.0f)`, after `HARRIER_NOZZLE_ROTATERATE` (Android's Planes.cpp:62), landed at 8d33f0 the same way. A constructor
that stores only zeros goes to `.bss` with the zero-initialised statics instead
([11-21-0120](2026-11-21-0120-an-object-whose-same-file-constructor-only-stores-zeros-lands-with-the-zero-initialised-statics-and-has-no-crt-xcu-entry.md)).
