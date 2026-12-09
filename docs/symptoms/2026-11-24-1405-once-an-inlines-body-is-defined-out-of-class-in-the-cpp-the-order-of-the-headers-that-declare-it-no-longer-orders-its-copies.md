# Once an inline's body is defined out of class in the .cpp, the order of the headers that declare it no longer orders its copies

Family: calls

**Symptom:** a unit's includes carry a comment that one header must come before another "for the inline emission order",
but the inline bodies it was about have since moved into the .cpp. sti (#4078) put Heli.h and script.h ahead of
credits.h in Main.cpp to keep the emission order. In the same change it moved `CHeli::GetNumberOfHeliSearchLights` and
`CCredits::Render` into Main.cpp as out-of-class `inline` definitions (Main.cpp:85-96 (at 9dc06b1e8), tagged `FAKEMATCH
(#4061)` as their homes are count-blocked).

**Try:** check the comment's claim again once the bodies are out of their headers. A header that only declares the
function has nothing to emit, so the copy's place follows the definition's place in the .cpp. aud47 (#4081) compiled
Main.obj with Heli.h after credits.h, which is Android's order, and with credits.h in alphabetical order, and both gave
the same code and function order. The copies of CTheScripts, CHeli and CCredits were in sections 65, 67 and 69 each
time. aud47 dropped the comment and put credits.h in alphabetical order (Main.cpp:38, Heli.h at :45).

So for a body that went out of its class to pay a count, only the out-of-class definition's place matters. The
headers that declare it can go back to the order Android or the alphabet gives them. This doesn't hold for bodies
still in a header: their order is the unit's include order and the precompiled header's (see
[11-24-0211](2026-11-24-0211-a-header-inline-the-unit-parses-before-a-precompiled-inline-it-calls-is-ready-holds-every-caller-to-the-end.md)
and [decompiling.md's calls table](../decompiling.md#calls-and-inlining-calls), "used inlines are emitted before the
file that uses them").
