# 2026-11-19: dec2, #1157 closed with a note at 4c2610

**Done:** comments and docs only; no bytes change (the maintainer's ruling on #3296, item 4).
- CEventHandler::ComputePotentialPedCollideResponse (4c2610, EventHandler.cpp) gets a note for the next agent there.
  Its two loads flip when the unit's count of new symbols changes, and the note points to
  docs/symptoms/2026-11-19-1136-count-fragile-functions-follow-a-units-total-new-symbols-mod-64.md.
- 4c2610 belongs in the count-fragile list. On 2026-11-19 it kept its bytes at every shift but 27-35 (11-19-1136), and
  11-15-0845 maps it too. docs/decompiling.md had no list, only prose naming some of them, so its count-fragile section
  now opens with the known functions, 4c2610 among them. The agents' brief names it too.
