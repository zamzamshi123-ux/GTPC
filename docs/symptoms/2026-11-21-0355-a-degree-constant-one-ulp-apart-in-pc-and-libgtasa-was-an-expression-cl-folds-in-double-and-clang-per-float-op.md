# A degree constant one ulp apart in PC and libGTASA was an expression: cl folds it in double, clang per float op

Family: floats

**Symptom:** a file constant in PC's `.rdata` and libGTASA's DWARF `const_value` for the same name differ in the last
bit, so no decimal literal gives both: watercannon.cpp's `PLAYER_SWATVAN_ELEVATION_MAX` is 0x3f1c61aa on PC and
0x3f1c61ab in libGTASA, `PLAYER_SWATVAN_GUN_ELEVATION` 0x3ec49809 and 0x3ec4980a (872a3c, 872a44). `0.61086524f` and
`0.38397244f` give PC's, `0.6108653f` and `0.38397246f` libGTASA's. The four other angles of the block (20, -20, 15 and
-10 degrees) are the same in both.

**Try:** write the angle through the file's degrees-to-radians expression, here Android's own macro (its
watercannon.cpp:24). cl 13 folds `35.0f * PI / 180.0f` in double and rounds once at the end, where clang rounds after
each float operation, so the one source gives PC's bits under cl and libGTASA's under clang for all six angles (wcf, in
#3645, untagged):

```cpp
#define DEGTORAD(x) ((x) * PI / 180.0f)
...
static TweakFloat PLAYER_SWATVAN_ELEVATION_MAX = DEGTORAD(35.0f);
static TweakFloat PLAYER_SWATVAN_ELEVATION_MIN = DEGTORAD(-10.0f);
static TweakFloat PLAYER_SWATVAN_GUN_ELEVATION = DEGTORAD(22.0f);
```

A Python check of the two roundings (`PI` = 3.1415927f) gives the same split: double then float is 0x3f1c61aa and
0x3ec49809, a float rounding after the multiply and after the divide is 0x3f1c61ab and 0x3ec4980a, and the other four
agree both ways. So a one-ulp PC/libGTASA gap on a constant that is a whole number of degrees is evidence that the
original had the expression, not a literal. It's the libGTASA side of
[11-13-1344](2026-11-13-1344-a-float-one-bit-off-androids-decimal-is-degtorad-of-a-whole-number.md), where the gap is
between PC and Android's decimal. A float local rounds the same expression the other way under cl
([11-19-2311](2026-11-19-2311-cl-folds-a-float-constant-expression-passed-to-cos-in-double-a-float-local-rounds-it.md)).
