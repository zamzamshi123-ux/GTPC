# A parameter that shadows a member: the `=` column tells `this->`, `Class::` and `(*this).` apart

Family: locals

**Symptom:** libGTASA's DWARF names a constructor's or setter's parameters after the members they set (`CRGBA::CRGBA`
takes `red`, `green`, `blue`, `alpha`), so `red = red;` would be a self-assignment
([11-20-1050](2026-11-20-1050-a-rename-is-byte-neutral-unless-the-new-name-shadows-a-member-or-global-the-body-uses.md)),
and several spellings reach the member with the same code.

**Try:** read the column of each store's row. r15c puts an assignment's row at its `=`
(lnm2, #3577), so the left-hand side's length picks the spelling. `CRGBA::CRGBA` (7170c0, color.cpp, lnm3 #3585):
libGTASA has the four stores at 10:12, 11:14, 12:13 and 13:14. Spliced into Android's color.cpp, the spellings give:

| spelling, after one tab | `=` columns |
|-|-|
| `this->red = red;` | 12/14/13/14, libGTASA's |
| `CRGBA::red = red;` | 13/15/14/15 |
| `(*this).red = red;` | 14/16/15/16 |
| Android's `red = r;` (its own four-space indent) | 9/11/10/11 |

All four give the same code under r15c, and `this->` gives cl's same bytes, so it landed:

```cpp
CRGBA::CRGBA(UInt8 red, UInt8 green, UInt8 blue, UInt8 alpha)
{
    this->red = red;
    this->green = green;
    this->blue = blue;
    this->alpha = alpha;
}
```

The same columns chose `GetRight().x = ...` over `this->xx = ...` in CMatrix::SetRotate (lnm2). color.cpp is its own
unit and PC's constructor is out of line, so color.h didn't change.
