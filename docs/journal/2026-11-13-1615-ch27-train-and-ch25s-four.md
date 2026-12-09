# 2026-11-13: CTrain::ProcessControl three locals short; PreprocessHierarchy's first loop (ch27)

**Done**

- `CTrain::ProcessControl` (6f86a0, #284): 17 to 7 differing instructions of the masked sequence diff, still a
  draft. Three changes: Android's six track sums without the draft's brackets round each product; the getter
  `CTrainNode::GetLengthFromStart` bracketed in train.h as GetCoorsX already was (the rest of train.cpp still
  matches); and one more bracket ahead of the sums (`(DesiredSpeed / 50.0f) - LinearSpeed`, though five other single
  brackets do the same). What's left is the x term of the two average-speed sums, and three more initialised named
  locals anywhere ahead of that statement (`int zz1 = 0; ...`) give a byte match.
- `CVehicleModelInfo::PreprocessHierarchy` (4c8e60, #96): 55 to 30 masked (69 to 42 unmasked), still a draft:
  `pFrame = (RwFrame *)nameAssoc.pObject;` at the start of each of the first loop's three arms. The first loop is now
  the original's; the second loop's zero in ebp is what's left.
- `CPlayerPed::FindWeaponLockOnTarget` (60dc50, #243): a note only (zero-store probes round the tag search; the
  five `false`s stay immediates).
- `CProjectileInfo::Update` (738b20, #329) and `CCarCtrl::PickNextNodeRandomly` (42de80, #27): measured, unchanged.
  The outer index declared once, the particle loop's index renamed and `gaProjectileInfo + i` change nothing in
  Update. In PickNextNodeRandomly the first loop's ecx is the inlined FindSequenceElement's argument, loaded once at
  the head of the body in the original and reloaded in each arm here; three other bodies of FindSequenceElement
  (result local, early return, `?:`) match on their own and don't change the draft. Note on the tool: cam4's sd.py
  doesn't normalise a scaled index's displacement (`[ecx*4 + 0x804]`), which counts 29 relocations in its 338.

**Learned** (docs/symptoms/2026-11-13-1606-*, two files)

- The rear loop entry's `xor edx, edx` ahead of `mov dx` comes and goes with one scheduler node in that block: a
  bracketed getter adds it. A small test shows the same with two constant stores against three.
- The order of an inline `operator+`'s x terms is the reference temporaries' C2 numbers mod 8 (the y and z terms
  are computed addresses ranked by the whole number). Those numbers don't move one per symbol: the first new local
  ahead takes them from 1791/1875 to 1876/1856.
- In the first loop of PreprocessHierarchy, one assignment ahead of an if-chain whose three arms all use it is one
  live range through all of them, spilled; the original has none, which is the assignment in each arm.

**Decided**

- No byte match for CTrain::ProcessControl with invented locals: three `int zzN = 0;` would be nonsense code, and
  the reference locals that move the numbers (a CColModel reference for the wheel height, a copy of BendyLimit) still
  need a third, and the one tried there (a position reference) changes the code. The draft's comment lists them.
- The bracket in the train getter is in the shared header and the matching build still matches; the extra bracket
  ahead of the sums only matters for the draft.
- For Android (the maintainer's issue to open): none here, as Android's sums are the original's form and the draft
  had moved away from them.

**Next**

- CTrain::ProcessControl: find three named locals the original has ahead of the static-frame block (a symbol the
  front end makes: a reference local, an inline helper's argument).
- PreprocessHierarchy: the second loop's zero range (from the assoc test) and pParentWheelAtomic in ebp.
- PickNextNodeRandomly: what makes cl keep FindSequenceElement's argument as a temporary of its own.
