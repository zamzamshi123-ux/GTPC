# A const_value 0 on a flag assigned a call's result is clang dropping the range, and a 0-then-1 list can be a literal `= true` store or `b = (x || y)`, so splice before converting

Family: locals

**Symptom:** libGTASA's DWARF gives a loop flag a location list that is constant 0 and then constant 1. Android's text
assigns the flag a call's result, and under r15c that text gives the flag a single `DW_AT_const_value 0`.
[11-15-1519](2026-11-15-1519-what-libgtasas-location-lists-settle-and-what-they-dont.md) reads a single const_value
as "never set". `FxManager_c::FreeUpParticle` (4a9400) is the case: its `done` is DIE 944, and Android has
`if (!pFxSys->m_mustCreatePrts) done = pFxSys->m_bpPtr->FreePrtFromSystem(pFxSys);`.

**Try:** store the literal: `if (Call()) done = true;`. libGTASA's `done` is 0 over [+0x4,+0x10) and 1 over
[+0x10,+0x3e). rck (#3935) spliced Android's fxManager.cpp with r15c. Android's assignment gives `const_value 0`.
Four other forms give libGTASA's list exactly: `if (FreePrtFromSystem(pFxSys)) done = true;` with or without braces,
with `== true`, and with the call folded into the `m_mustCreatePrts` test by `&&`. So the original stored a literal
true there. A const_value 0 on Android's form isn't a flag that was never set: clang dropped the range of a value that
wasn't constant. Read a const_value on a local the text assigns from a call that way, and splice before believing
it. A 0-then-1 list places the stores
([11-20-0306](2026-11-20-0306-a-constant-range-that-starts-after-the-declarations-with-a-line-0-row-is-a-statement-not-initialisers.md)),
but it can't tell the four spellings apart. cl 13 gives `bool8 done = false; while (!done) { ...; if
(!pFxSys->m_mustCreatePrts) { if (pFxSys->m_bpPtr->FreePrtFromSystem(pFxSys)) { done = true; } } }` the same bytes.
rck landed that and removed the #3818 tag (fxManager.cpp:344-366). Android's own form is 44 bytes off
([11-22-1543](2026-11-22-1543-a-located-dwarf-local-holding-a-call-result-our-text-indexes-with-directly-is-a-named-copy-pc-folded.md)'s
flag-loop bullet). Before that, decompiling.md's `FreeUpParticle` row matched a do-while (#81).

`vloc.py OBJ MANGLED [names]` (`~/.cache/gtasa-pc/fm/rck/kit/`) prints each local's ranges as offsets from the
function's start, for libGTASA or for a spliced object, so the two lists can be compared line by line. rck left two
leads here. The test's rows are 953:7 and 953:15, and rck asked whether an `if(` spelling explains the second. libGTASA
also has one more line ahead of that test than ours.

**A 0-then-1 list doesn't always mean a literal `= true` (shp3, #3974).** This file's title said it did. In
`CEventHandlerHistory::IsRespondingToEvent` (4b8b90), `b` (DIE 77) is 0 over [+0x14,+0x22) and 1 over [+0x22,+0x54),
and ours already gives that list with `b = (m_pCurrentEventActive || m_pStoredEventActive);` in the `iEventType == -1`
arm (EventHandler.cpp:67). The 1 starts after the else arm's first select (`moveq r4, #0x1` on 85:68) and runs to the
end, over the -1 arm too. There libGTASA sets `b` through the `||`: `movs r4, #0x1` on 0:28 for the first operand and
`movne r4, #0x1` on 80:31 for the second, with no store of a literal. shp3 spliced ours and three literal-true forms of
that arm with r15c (`~/.cache/gtasa-pc/fm/shp3/cc/`). Ours gives libGTASA's list and 84 bytes. `bool b = false;` with
`if (... || ...) b = true;`, a `b = false;` in each arm before that `if`, and an if/else of `true` and `false` give 86,
86 and 88 bytes, start the 0 at +0xa or end the 1 elsewhere, and the if/else adds a third range of 0. So the list here
comes from a short-circuit `||` and the literal stores of the other arm, and FreeUpParticle's literal `done = true`
stands on its own splices. Before turning a computed bool into a literal store, splice both and compare the code
too.
