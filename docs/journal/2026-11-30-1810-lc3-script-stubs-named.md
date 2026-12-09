# 2026-11-30: script.obj's three stubs named by the naming rule (#4475)

**Done:** script.obj's stubs nullsub_236 (4634f0, defined inside PedIntelligence.h for script.cpp, FAKEMATCH #4561),
nullsub_237 (463530) and nullsub_238 (4650e0) are `EmptyScriptFunction1` to `EmptyScriptFunction3`, each with
"real name unknown: an empty function nothing calls (was nullsub_NNN)", as streaming's, phones', tag's and Frontend's
stubs are named (the maintainer's answer to #3296's "stub and nullsub names": the naming rule). config/matched's
symbols follow. No DWARF or Android name exists for any of them (no reference in the exe; libGTASA has no identity for
them, docs/journal/2026-11-29-1930-wpi-*). PedIntelligence.h's definition sits under script.cpp's define, so no other
unit's symbols change. Same bytes, the same copies out of order (seq2) and LINK 7 image as main, `.bss` the same.

**Measured, not landed:** EmptyScriptFunction3 (was nullsub_238) is the last own function before script.obj's late
copy run in our object, where the original has it inside that run, between CDecisionMaker() (4650a0) and
CDecisionMakerTypes() (4650f0). Made to wait a pass by a call to an empty inline defined after it, it joins the late
run only after every copy of it (right before CMissionCleanup(), script 4 -> 3 copies; anywhere else in script.cpp it
comes after CMissionCleanup()). That form defines an inline in the unit to steer the order, which the inline rule
forbids, so the three copies (GetAt, GetIndex, CDecisionMaker()) stay.
