# An incremented-local pad can yield to one used bool holding a compare, and a dead temporary or dead calls to a few used locals

Family: locals

**Symptom:** a tagged pad that isn't a plain count of unused locals, so the N-for-N swap of
[11-24-0731](2026-11-24-0731-cl-13-pads-of-unused-locals-count-locals-not-positions-so-n-used-locals-naming-values-the-code-already-computes-pay-them-anywhere-in-the-function.md)
doesn't apply directly. Either the locals are incremented (`Int32 nUnused0 = 0; nUnused0++;`, five times at the top of
`CHeli::ProcessControl`, #2518), each increment being a statement in the IL as well as a symbol. Or it's a probe that
numbers cl's temporaries with dead code: `CPhysical::ApplyCollision(CPhysical *)`'s dead `CVector(0.0f, 0.0f, 0.0f);`
(#2116), or `CRope::Update`'s eight dead `SetMoveSpeed` calls in a `bDebug2` block (#2739's second site).

**Try:** used locals that name values the code computes, tested one at a time and then together (pad2's
`~/.cache/gtasa-pc/fm/pad2/kit/pp2.py`, configs in `fm/pad2/cfg/`). Put compare- and conversion-shaped locals first.
pad2 (#4067) paid these with the same bytes:

- Heli's five increments went for ONE local, `bool bWanted = FindPlayerPed()->GetWantedLevel() != 0;`, ahead of the
  police-helicopter speech (Heli.cpp:297), and no pad. None of the other 20 candidates pad2 tried in the function
  matched on its own, including `Int32 WantedLevel` for the wanted-level switch and
  `bool bRopeFinished = !m_SwatRopeActive[Rope];`. pad2 didn't measure the same bool without the `!= 0`.
- In `CCarCtrl::PickNextNodeToFollowPath` the old pad was 11 unused locals and `nUnused0++`. The increment's part went
  to `UInt32 TimeToLeaveLink = ... TimeToLeaveLink + ... TimeToGetToNextLink;` (carctrl.cpp:4484), with the member's
  own unsigned type. The same local as an Int32 gives the long-link test's other term order. The other ten locals
  there turned out to be a pad as well, so this one shows only how the conversion works. It isn't a payment (see
  [11-24-0813, a used-local payment](2026-11-24-0813-a-used-local-payment-is-still-a-pad-when-its-locals-are-there-only-to-be-counted-used-once-unknown-to-the-dwarf-and-noted-as-the-mechanism.md)).
- ApplyCollision's dead temporary went for two locals, `bool bPhysicalStatic = pPhysical->GetIsStatic();`
  (Physical.cpp:2408) and `float fSmashImpulse = fSmashMult * fImpulseMagnitudeA;` (Physical.cpp:2490). None of 13
  single candidates was enough, as each left 8 bytes at +2b6, while any two neutral ones matched. Two, 18 and
  26 added locals match, a residue mod 8 or 16
  ([11-20-0045](2026-11-20-0045-a-pads-matching-counts-say-whether-it-is-a-residue-a-threshold-or-a-window.md)).
  The old tag had already noted that 18 or 26 dead ints work.
- Ropes' dead calls had raised `RopeBaseSpeed.y`/`.z`'s late numbers past the 2048 wrap for
  `WeightSpeed += RopeBaseSpeed`'s operand order. They went for four locals: `fSwayY`, `fParentShare` and `fFallDist`
  in the point loop (Ropes.cpp:573-578), and `CamToRope` for `DistToCam` at the top (Ropes.cpp:544). Only locals ahead
  of the use worked, in the point loop or at the function's top.

**Where it falls short.** pad2 measured these, and their tags stay:

- `CVehicle::FlyingControl` (#2881): 12 used locals each pass on their own with 8 of the 9 dead products. With no
  products, though, 1 or 2 locals leave 24 bytes at +163, 3 or 4 move `ms_fTimeStep` at +118d, and 5 or more make the
  code before the +11a jump table 4 bytes shorter. In a function this big, more than about four stack-slotted locals
  change the frame and the encoding, so the count can't be paid without moving the frame.
- `CreateRoadsignAtomicA` (#2671): each `bool bXCreated = p != NULL;` pays about one of the 39 incremented floats, so
  five leave 34. There's no readable 39.
- `TestSphereTriangle` (#2721): even with both dead blocks kept, one extra named local changes 6 bytes at +222.
- `ProcessAIHeli` (#2302): each of nine used locals fails exactly as the one-bracket baseline does.
- #2739's first site: none of the 48 `DotPr` term and operand orders matches without the dead block (15 or 16 bytes at
  +8b1).
- `CreateRoadBlockBetween2Points` (#2751): storing `TowardPlayerUnit.y` before `.x` fixes that half of the probe, but
  196 bytes at +655 from OurMat's translation remain. This is a lead only.
- #2748 (sum, named target and member-wise constructor forms) and #2970 (a named `CRect` or `bOnScreen`) failed too.
- #2730 (95 dead IL statements), #2732 (it steers the unroller), #2740, #1067 and #2735 weren't tried.

A brace added to hold a new local can rename a function-local static further down. pad2's braced `fMinZ` in Ropes'
`if (bSitOnGround)` arm did that. It's written up in
[11-16-2352](2026-11-16-2352-a-new-block-renumbers-a-functions-static-locals-and-only-the-full-link-sees-it.md). Same
bytes isn't enough on its own. aud44 (#4070) judged Heli's, Physical's and Ropes' locals readable, the last two
borderline, and put the tags back on #4067's train and carctrl locals, as the used-local payment file above explains.
