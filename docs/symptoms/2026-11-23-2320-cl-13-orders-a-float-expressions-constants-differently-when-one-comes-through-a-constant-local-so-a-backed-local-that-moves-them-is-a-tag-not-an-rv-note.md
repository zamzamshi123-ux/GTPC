# cl 13 orders a float expression's constants differently when one comes through a constant local, so a backed local that moves them is a tag, not an RV note

Family: floats

**Symptom:** libGTASA's DWARF has a local that holds a constant for part of the function (a `DW_OP_constu k,
DW_OP_stack_value` range), and Android's text writes an expression through it. Ours writes the constant in as
literals. With the local, cl 13's code does the same operations, but two loads are swapped and the constants sit in
another order in `.rdata`. With the literals it matches.

**Try:** keep the literals and tag the site, rather than giving it an RV note. An RV note says PC's code rules out
mobile's form, as a code path the bytes don't have. Here the code is the same, and only the order cl gives the
constants and their loads changes. That's a difference on cl's side, so the backed form isn't ruled out. lds20 (#3976)
met it in `CCam::Process` (526fc0). libGTASA declares `Multiplier` on 515 with `Length`, and `Multiplier`'s list is
const 0 over [+0x5a,+0x4dc) and then const `0x3f651eb8` (0.895f) over [+0x4dc,+0xedc). Android's own text has `float
Multiplier = 0.0f, Length = 0.0f;` and later

```cpp
Multiplier = 0.895f;
SpeedVar = (1.0f - Multiplier) * SpeedVarDesired + Multiplier * SpeedVar;
```

(its Camera.cpp:332 and 393-394, from its own drafting, not a PC-forms wave). Under cl 13 that form puts 0.105f ahead
of 0.895f in `.rdata` and swaps the two loads: 17 bytes differ from +0x2e6. Ours keeps `SpeedVar = (1.0f - 0.895f) *
SpeedVarDesired + 0.895f * SpeedVar;` under a `FAKEMATCH (#3818)` comment that gives the DWARF's list and Android's
text (Camera.cpp:12415-12419 on main dfa9bbb28). The tag is a comment only, so it costs Camera.cpp's count nothing.
Where a constant local of this kind changes no order, write it, as cro's constant initialisers are
([11-23-1432](2026-11-23-1432-a-constant-initialiser-whose-range-libgtasa-starts-at-the-declaration-is-free-under-cl-13-unless-the-locals-address-escapes.md)).

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA or Android contradicts needs no FAKEMATCH tag, and the tags here that rest only on that are
history. The evidence is still how to read what the original wrote.
