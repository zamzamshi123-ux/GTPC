# tiny2: the game drafts pass 3 left closest

Six drafts that pass 3 (#2001) left a few instructions off, plus PlayerControlFighter after #2002.

- `WellBufferMe` (509ae0), 3 off: the original stores DeltaChange to TheTarget's slot and reloads it at the first
  loop's test. Only computing DeltaChange a second time inside the angle branch gives that: matched, FAKEMATCH #2006.
- `CAEVorbisDecoder::Initialise` (5024d0), 4 off: matched with `bResult = false;` repeated before the member store in the
  short-stream arm and `else bResult = true;` (symptom 1519). A sweep of ~80 return/assignment combinations found it
  first at 2 off ("ternary"), then statement order fixed the rest.
- `CRadar::TransformRadarPointToScreenSpace` (583480), 16 off: matched by dropping the width local and bracketing
  `(0.5f * HUD_X(94.0f))` (symptom 1520).
- `CStreaming::GetNextFileOnCd` (408e20), 28 off: matched by Android's while loop with the step before each RequestModel
  call (symptom 1518).
- `CPointLights::GenerateLightsAffectingObject` (6ffbb0), frame only: slot order unmoved by 0-63 extern declarations,
  unused locals, scopes, helper forms; not a symbol-count effect. Still a draft.
- `pluginEnvMatCopyConstructorCB` (5d9600): offsetInObject stays in edi through ~25 more variants. The sibling Atm
  copy constructor's original also leaves edi to the memcpy, so the cause is probably shared. Still a draft.
- `PlayerControlFighter` (687530): 16 -> 6 bytes with the 2-player branch's direction built component by component
  (#1860's technique); the break-fight MagnitudeSqr order is left.

Tools: `build/tiny2/fv.py` (whole-function variants, prints sv.py's score and try-func's byte count; the byte count
sees stack-offset changes that sv.py's normalisation hides).
