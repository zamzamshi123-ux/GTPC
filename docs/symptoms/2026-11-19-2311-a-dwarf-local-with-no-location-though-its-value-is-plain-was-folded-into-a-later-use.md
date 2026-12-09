# A DWARF local with no location though its value is plain was folded into a later use

Family: locals

**Symptom:** libGTASA declares a local that our text assigns from an obvious expression, but the local has no location
list at all, as if it were never assigned. `CPointLights::GenerateLightsAffectingObject` (6ffbb0): `DotPr`, the sum of
three products, has no location; ours assigned the sum and negated it in the next statement.

**Try:** look for the form whose value clang folds into a later statement, and splice it into Android's file with r15c
to check (lds, #3482). With the negation in the assignment, it folds into the later `DotPr - 0.5f`, `DotPr` loses its
location as in libGTASA, and only that form gives 223's columns (66, 69) and 224's (97) one statement column (14). The
full set spliced gave 704 of 704 bytes, with every inlined-parameter and location-list difference gone, and cl matched:

```cpp
DotPr = -(CMaths::MultNorm(DirX, aLights[Light].Dir.x) +
          CMaths::MultNorm(DirY, aLights[Light].Dir.y) +
          CMaths::MultNorm(DirZ, aLights[Light].Dir.z));
Multiplier = CMaths::MultNorm(
    Multiplier, CMaths::Max(0.0f, CMaths::MultNorm(DotPr - 0.5f, 2.0f)));
```

The location list can also tell two tails apart that give similar code: in `CVehicle::GetVehicleLightsStatus` (6d55c0)
lightsOn's list (=0 =1 =0) comes out only with `lightsOn = false; return lightsOn;` after the gang test, where
`return false;` inside the `if` gives a branchy tail (0 of 248 bytes) and another list (a lead, not tried under cl).
What location lists settle in general is [11-15-1519](2026-11-15-1519-what-libgtasas-location-lists-settle-and-what-they-dont.md).
