# 2026-11-27: #3750/#3751 (pchc) the copies that follow own functions are stubs at header places, and what the precompiled copies say about the original's .pch

**Asked (maintainer, 2026-11-27):** the goal is a final build from the sources and the original tools only, LINK 7.0
with no order emulation. This pass takes the precompiled-copy causes of cpo's census (#3750 7216644711):
- the 310 copies that only follow own functions, which cpo read as a precompiled-header merge (PedIntelligence.obj's
  102, then script 38, streaming 38, AEUserRadioTrackManager 23, Main 16 and AESoundManager 16);
- the precompiled copies merged at another place (101 + 37).

From pch5's offset rule and the copies' places, work out what the original's precompiled.h held and in what order,
test it game-wide, and land the best backed arrangement.

**Answer:** neither group is an order of precompiled.h that the sources can take now, so nothing in the build changes.
- **Most of the 310 aren't precompiled at all.** 209 of them sit behind 16-byte stubs with no caller, which our
  sources write as free functions in the `.cpp`. In the original each stub sits at a header inline's place among that
  header's own copies, so it's a copy ([symptom](../symptoms/2026-11-27-1141-an-own-stub-among-the-originals-inline-copies-is-a-header-inline-copy-not-a-precompiled-merge.md)). A precompiled merge can't put stubs that are defined next
  to each other 13 to 19 copies apart.
- **The precompiled copies bound the original's `.pch` offsets, but the bounds don't meet.** Timer.h and Streaming.h
  want to be later, and the maths and animation headers earlier, which is pco's fit again. But one header's bounds
  contradict each other across units. The units' own IL differs from the original's, so a list change can't place
  them without holding functions ([symptom](../symptoms/2026-11-27-1142-a-precompiled-copys-place-in-the-original-bounds-its-pch-offset-by-the-units-records-around-it-and-no-list-meets-every-units-bounds.md)).

**Baseline:** main 631c4d8fc, `matches`. Measured with the cpo kit (seq2.py, then `link7.py --compare` and
`build.py --link-only --link7`):
- copies out of order: 1,126 of 5,096;
- own functions out of place: 18;
- LINK image: 471,508 bytes differ (compact), 467,817 (patched).

This entry changes only docs/, so those numbers stand.

## Done

- **The stubs.** `stubs.py` lists the own functions of 16 bytes or less that the original has with a copy on either
  side. Each one is in the symptom's table with its neighbours' headers. The ones behind cpo's 310 are:

  | unit | copies | stubs |
  |-|-|-|
  | PedIntelligence | 102 | PedIntelligenceReturnFalse, nullsub_402 |
  | streaming | 38 | nullsub_212, EmptyStreamingFunction1, 2 and 3 |
  | script | 38 | ScriptReturnZero, nullsub_236, 237 and 238 |
  | Main | 16 | EmptyMainFunction1 |
  | Frontend | 8 | EmptyFrontendFunction1 and 2 |
  | tag, phones, TimeCycle, StencilShadows | 2, 2, 2, 1 | one each |

  The other 101 follow functions with code, and those are holds or vtable groups: InitializeUtrax 23, `CAESound(CAESound
  &)` 16, TaskFlee 9, TaskPolice 7, TexturePool 6, Entity 6 and AnimBlendNode 5.
- **cl 13, scratch unit** (`e2/`): an inline the unit's compiled code refers to gets its copy in the header's order,
  ahead of the unit's functions. That holds when every call to it is inlined, and when the only use is dead (`if (0)
  v.Clear();`). A use inside an inline body that nothing compiles emits nothing.
- **Trial, PedIntelligence** (`trial_pi.py`, `unitorder.py`, restored after):
  - Android declares `CVehicleThreats::IsThreat(const CVehicle &) const` with no body (its PedIntelligence.h:306),
    between CSexyPedScanner and CNearbyFireScanner. 5feba0's `xor al, al; ret 4` is that member returning false.
  - With the body and a call in ScanForVehicleThreatEvents (a loop on the DWARF's `i`), its copy lands between
    5feb90 and 5febb0, exactly the stub's place.
  - Not kept. The call is invented, so it would be a FAKEMATCH. nullsub_402 has no candidate as clear (CDecisionMaker's
    or CDecisionMakerTypes' empty members). Until it's placed, the 100 copies after 5fec80 stay 16 bytes off, so the
    image would gain only about 10 copies.
- **The merge model on our build:**
  - `gatherall.py` collects every unit's `ex` records and its `.pch` records, both named from the unit's own `gl`:
    353 units in under 3 minutes. Naming the `.pch` from a plain compile of the header, as pch5's `pchmap.py` does,
    leaves 361 of the 420 records without a name, as the numbers differ.
  - IplStore.obj's head is the two record sets merged by offset, exactly.
  - Over the game, 72.7% of the 4,630 copies that have a record come out in offset order.
- **Bounds** (`bounds.py`): each precompiled copy between two of the unit's own in-order records in the original. The
  symptom gives the numbers. Of 330, 87 fit our offsets, 128 want an earlier record and 115 a later one. 68 of the later
  ones lie past the whole `.pch`, so they're late copies.

## What the evidence says about the original's precompiled header

- **The PedIntelligence pattern says nothing about it.** Its two stubs are PedIntelligence.h's places: CVehicleThreats'
  between the scanners, and the decision makers' after CDecisionSimple. So the pattern doesn't argue for
  PedIntelligence.h in the `.pch`. crS's `.bss` row for it (2026-11-21-0831) stands on its own, and still costs carai's
  and carctrl's counts unless player.h comes first.
- **Order:**
  - Timer.h wasn't first: 9 units want its copies later, and none wants them earlier.
  - Streaming.h came later than ours: 19 units against 2.
  - Quaternion.h, Rect.h, Vector2D.h, AnimBlendHierarchy.h, CompressedFloat.h and AESoundManager.h's copies come
    earlier in the original than ours. That fits an earlier place, or more IL of the units' own ahead of them.

  This is the same direction as pco's fit (#4193) and ord2's "Timer.h's accessors first" tension.
- **Content.** Nothing in the copies says a header was out of the `.pch`. carctrl's maths copies and IplStore's CRect
  copies come ahead of records no `.pch` offset can be below (`ex` 0x72, 0x61f). So those units had IL of their own
  ahead of the record, or the record came later in their parse. That's an include and IL question (inc's), not the
  list's.
- **No list was landed.** The bounds contradict each other within one header (Clock.h below 0x2078 in gamelogic and
  above 0x69bb in TimeCycle). pco's T1 already measured the whole fit: function order 42 → 148. So a list move here
  buys copies with holds, and the copies can't all be met until the units' own IL is.

## Next

- Stubs: each wants a name from the header that declares the inline at its place, and a use that emits it. Look first
  at Android's body-less declarations between the neighbours (11-13-0426, 11-14-0143). PedIntelligence's IsThreat is
  the clearest. Its use needs evidence (ScanForVehicleThreatEvents' DWARF locals `vPedPos` and `i` are all there is), or
  a FAKEMATCH under a cleanup issue. A unit gains its copies' bytes only when all of its stubs are placed.
- The precompiled copies: score each unit's include and IL changes with `bounds.py` (no compile of the list needed),
  smallest gaps first: AESoundManager.h's median is 0x715.
- Scratch: scratchpad/pchc/, backed up to ~/.cache/gtasa-maintainer/pchc/ (`kit/`, `journal.md`, `stubs.txt`,
  `b_main.json`, `s2_main.json`, `measure-main.log`; `g-main.json` can be remade with `gatherall.py`).
