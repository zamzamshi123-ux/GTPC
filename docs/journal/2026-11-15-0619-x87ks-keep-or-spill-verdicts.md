# x87ks: keep-or-spill verdicts computed for three drafts

**Matched:** `cTransmission::CalculateDriveAcceleration` (6d05e0). With C2's weight function read (107a43c3: +2 per
float def, 0 per read, -1 per edge it dies on) the gap was a priority order: fMult (7) went before fScale's final web
(6), so fScale spilled when fMult was written first in the first two arms. Android's per-flag-arm
`fScale = 1.0f + k * fMult * fMult;` (the line table's merged rows; fMult holding the gear fraction, as the DWARF has
it) gives fScale five defs (10), and the original's spill of fMult's 1.0f in those two arms follows.

**Requirements recorded, not matched:**
- `CAEPedAudioEntity::Service` (4e2ee0): no x87 verdict differs. fForwardSpeed is kept with no check in both, every fRatio
  web is memory; the clamp's compares read fForwardSpeed because the copy `fRatio = fForwardSpeed` is propagated before
  C2's x87 stage. The original's IL compares fRatio.
- `CTaskComplexProstituteSolicit::ControlSubTask` (6669d0): both differences are refused by rule B in the original:
  the force product is computed after them but before their pushes. Ours computes it at its push. Named fY/fX store the
  first and forward the second; `fForceVal = fRand * fForceVal;` between is forwarded too; the Max call in the
  argument moves the calls; none is the original's order.
- `CRadar::DrawBlips` (588050): its x87 verdicts are already the original's; the 8 bytes are the squares' commute order.

**Tools:** `ida/x87/kit/hk.py` works on a current worktree with NAME = 0x1084bbf8 (patch-c2.py's `build()` site
"name"); the IR dump with the old NAME crashed C2 (C1001). Back up `build/logging-cl/BIN/C2.DLL` to
`build/x87/orig/C2.DLL.logging-orig` first and `hk.py restore` afterwards.
