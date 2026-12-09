# A DWARF `CRGBA` local where PC stores the four bytes stays tagged, as PC's CRGBA constructor is out of line

Family: classes

**Symptom:** libGTASA's DWARF declares a colour local as a `CRGBA` (Android's text has `CRGBA x(r, g, b, a)`), and PC's
code stores its four bytes in place, which our `RwRGBA x = {r, g, b, a};` matches. With the DWARF's `CRGBA x(...)`
cl 13 calls PC's out-of-line `CRGBA::CRGBA` (7170c0, color.cpp) and the function differs. p3c (#3534) measured four:

| function | DWARF line | `CRGBA x(...)` differs (the tag's count) |
|---|---|---|
| CClothesBuilder::CreateSkinnedClump (5a69d0), `white` | 685 | 442 bytes |
| CPostEffects::HeatHazeFX (701780), `colDummy` | 4252 | 460 bytes |
| CFallingGlassPane::Update (71aa10), `colGlass` | 232 | 157 bytes |
| CSkidmarks::Render (720640), `skidColor` | 451 | 475 bytes |

**Try:** keep the `RwRGBA` brace-init and tag the site under #3489 with the DWARF's line and the cost, as #3534 did
(HeatHazeFX's and glass's untagged notes became tags):

```cpp
// FAKEMATCH (#3489): libGTASA's DWARF declares skidColor as a CRGBA (451, as Android's
// CRGBA skidColor(0, 0, 0, 255)); with that form cl calls PC's out-of-line CRGBA::CRGBA and differs (475 bytes)
RwRGBA skidColor = {0, 0, 0, 255};
```

p3c's lead, a constructor inline in PC's color.h with 7170c0 only a COMDAT copy, is ruled out (rgb,
[#3489's comment](https://github.com/Almamu/gtasa-pc-matching/issues/3489#issuecomment-7028611298)): 7170c0 is a real
out-of-line color.cpp function, called directly 257 times from 32 units and never address-taken, and an inline body
would have made those calls in-place stores. libGTASA has it out of line too (color.cpp:8, no inlined copy), and its
own four functions call it. On PC none of the four units calls it: PC stores the colour in place, so PC's own text
differs from mobile's at these sites, most likely an `RwRGBA` as ours has it. decompiling.md's HeatHazeFX row has the
`RwRGBA` match itself (#40); this file adds that the DWARF contradicts it at every site measured.

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA or Android contradicts needs no FAKEMATCH tag, and the tags here that rest only on that are
history. The evidence is still how to read what the original wrote.
