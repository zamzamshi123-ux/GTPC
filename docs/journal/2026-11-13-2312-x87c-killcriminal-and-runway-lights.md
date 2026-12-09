# 2026-11-13: KillCriminal::ControlSubTask and DrawEntityBlip match; x87 one-slot scan (x87c)

**Done**

- `CTaskComplexKillCriminal::ControlSubTask` (68e950) matches: the evacuate event's weapon test is an `else if` with a
  `SetResponseTaskType` per arm instead of a `?:` argument (symptom 2026-11-13-2309). The `?:`'s front-end temporary
  was the only allocator range that went away; the `lea` for `&event` then takes edx. `dual.py`: cl 13 matches, VC10
  still differs from Steam's 6bc1c0 (certain) elsewhere in the function (a compare of a float against a constant
  turned round, about +0x4e9), so it's accepted as matching only.
- `CRadar::DrawEntityBlip` (587000) matches with a file-local DEGTORAD at the four runway angles (symptom
  2026-11-13-2310); the map runway's `float dir = (...)` bracket stays, tagged FAKEMATCH #2331. `dual.py` says dual
  (VC10 matches Steam's 5a44b0); it's matching on cl 13, so it's accepted as matching.
- The three drafts named for the bracketed-cast lever already match on main (506800 by #2122, 73d1e0 and 545980 by
  #2019), so there was nothing to do there.
- Scan: a register-masked sequence diff of every game draft (mrank.py) with a pass that pairs an instruction only in
  ours with the same one only in the original within four places, kept where an x87 instruction is next to it
  (`build/x87c/mv.py --moves`, 41 drafts). Most `fild` differences are stack slots, not order. 587000 was the only
  close one of the "integer instruction one slot from an x87 one" kind. `CCarCtrl::UpdateCarOnRails` (436540) has
  one in its first region but also a structural difference (one shared wobble sum), and bracketed casts didn't help:
  notes in its comment.

**Learned**

- A `?:` passed to an inline setter is a live range of its own even when cl folds both arms into one store; the
  if/else form gives the same instructions without it.
- Brackets round a lone member read inside a macro (DEGTORAD's `(x)`) are a `#615` node like a bracketed cast's,
  and delay the multiply that follows it.

**Next**

- Other moves from the scan, closest first: 6d05e0 (a `1.0f` local stored then loaded, not scheduling), 588050
  (operand order, claimed for #2247), 6997e0 CCover::Update, 6af420 PlaceOnRoadProperly, 6b9250 CBike::ProcessControl.
