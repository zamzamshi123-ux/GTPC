# 2026-11-20: fmb, the maintainer's ruling on class ST: five placeholder-stub issues' tags become notes

**Done:** comments only, so neither exe's bytes change. The maintainer accepted class ST of fmb's #3296 triage
(2026-11-20): placeholder stubs that have some evidence, closed under #3299's naming rule plus ruling 1 (membership
needs no tag). Each tag becomes a note saying the real name is unknown and what the evidence points at:
- #2870: Entity.cpp's two forwarding inlines.
- #2909: Camera's sixteen stubs. Some may be the DWARF's undefined CCam members.
- #2913: Pad.cpp's two. libGTASA's Pad.o names them CPad::ProcessPCSpecificStuff and UpdatePadsTillStable.
- #2915: Frontend.cpp's two empty functions. They sit in the file's run of header inline copies.
- #2917: hud.cpp's IsInRange10To15. It heads the file's run of header inline copies.

The names stay as they are, so config/matched doesn't change and nothing renumbers Camera.h's or Pad.h's count-fragile
units. #2913's two can take libGTASA's names as CPad members once Pad.h's count windows can be paid for.
