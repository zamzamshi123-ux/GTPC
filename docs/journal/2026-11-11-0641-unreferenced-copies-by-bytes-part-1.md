# 2026-11-11: 90 unreferenced inline copies below 4c0000, found by their bytes

**Done:** 90 placeholders from 403db0 to 4abf00 match, each from a compiled file that already emits a copy with the same
bytes under one name: CRect's, CEntity's type and flag getters, CStreamingInfo's flags, CPopulation's group getters,
CColPoint's setters, colour and decision-maker helpers and the like. Nothing in `asm/` refers to them.

**Learned:** the alias-row sweep only finds copies something calls. Comparing the build's objects with the asm byte for
byte finds the rest ([symptoms](../symptoms/2026-11-11-0641-unreferenced-copies-found-by-their-bytes.md)).

**Decided:** only copies whose bytes give one name, a name no other address has, and an emitter whose code sits next to
the copy; the 63 with no emitter nearby and those only claimed files emit (carctrl, gamelogic, Camera, Events,
ColModel, script6, script11) stay in asm. These are attributed by bytes, one name and position, not by a caller: a
getter's copy can't be told from another class's identical getter that no compiled file has yet.

**Next:** the 119 at 4c0000 and above, in a second pull request.
