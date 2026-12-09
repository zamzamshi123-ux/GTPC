# A same-bytes build doesn't test function-local statics' order, and the original's isn't simply declaration order

Family: data

**Symptom:** you're naming or ordering a function's statics from libGTASA's DWARF (two or three no-location statics,
two or three labelled `.data` values), and want the addresses to say which name goes with which value, or the build to
say whether the order is right.

**Try:** choose names by value and meaning, not by address order, and don't take a matching build as evidence for the
order. cl gives each function-local static a `.data` section of its own and `config/data` places each by its symbol,
so swapping two declarations changes no byte (sta2, #3562). And the original's addresses don't follow the declaration
order one way:

- CPhysical::ApplyFriction (sta, #3557) runs forwards: the DWARF declares `TEST_FRICTION_SIDE_LIMIT_MULT` (4139),
  `_DOTPROD` (4140), `_SPEED` (4141), and PC has them at 8cd7c4, 8cd7c8, 8cd7cc, MULT first though it's read last. That
  is what the names of 8cd7c8 and 8cd7cc were taken from. Correction (aud5, #3575): that order is no evidence. In all
  four functions here the addresses run in reverse order of first reference in PC's code
  ([11-20-1051](2026-11-20-1051-function-local-statics-addresses-run-in-reverse-order-of-their-first-reference-in-pcs-code.md)),
  and in ApplyFriction that reverse order happens to give the declaration order. The DOTPROD/SPEED pairing rests on meaning alone.
- Main.cpp's two pairs (sta2) put the second-declared at the lower address: NewTileRendererCB declares
  `gDegreeShadowZBufferFix` (1993) then `smallestZUnit` (1994), and PC has 1/2^24 at 8cd4d4 and 2.0 at 8cd4d8;
  RenderScene's `gBufferFixAmount` (3278) and `smallestZUnit` (3283) are at 8cd4f0 and 8cd4ec. The values decide there:
  the `1.0f / 16777216.0f` is the unit, the 2.0 the multiplier.
- Process_DW_PlaneSpotterCam's `gMaxHeightDiffForPlaneSpotter` (18311) and `planeSpotterTrans` (18312) were matched to
  8ccd90 (the z drop, a height difference) and 8ccd8c by meaning, with `numAttemptsForPlaneSpotter` (18309) at 8ccd94
  above both.

```cpp
// the function's statics in libGTASA's DWARF: gDegreeShadowZBufferFix (1993; was gBufferFixAmount, which is
// RenderScene's) and smallestZUnit (1994), unused by mobile's code; PC reads them at 8cd4d8 and 8cd4d4
static float gDegreeShadowZBufferFix = 2.0f;
static float smallestZUnit = 1.0f / 16777216.0f;
```
