# 2026-11-16: asm20, FlyingControl's frame and notes on CamControl

**Done:**

- **6d85f0 `CVehicle::FlyingControl`: 377 -> 64 instructions off (46 with the frame masked, unchanged).** libGTASA's
  location lists and columns: the Dodo's lift is assigned to fRudderForceMag (not fTailPlane), and the upright wind
  tilt arm stores `fForceOffset = -MIN(...)`, with `float fForceOffset = 0.0f;` and the four tilt calls' products in
  libGTASA's order (no byte changes for that). Every local is now in the original's slot (symptom 2026-11-16-0519).
- **527fa0 `CCamera::CamControl`:** unchanged; four forms of the car garage block's zone arm recorded in its comment.
- 4e7990, 710d50, 70e1c0, 70e2d0: claimed, not compiled (every recorded probe is scheduling or a constant fold, and
  libGTASA has no rows for 4e7990).

**Learned:** a location list range that starts at another statement's last instruction says which local the original
assigned that value to, and a local reused that way can move a whole frame.

**Next:** FlyingControl's colouring (pPad in ebx, nType in edi, the accelerate-minus-brake temporary in ebp in the
original; in the log nType's pieces are dropped at prio -187 and -139).
