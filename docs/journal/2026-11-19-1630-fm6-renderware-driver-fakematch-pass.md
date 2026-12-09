# 2026-11-19: fm6, the RenderWare driver FAKEMATCH issues: SubmitNode's hr initialiser and the morph clamp's chained zero

**Done:** a pass over the 13 open FAKEMATCH cleanup issues whose tags are all in src/RenderWare/driver. Two tags go,
comments only, and the exes' bytes don't change.

- **#3002, part 4** (`rxD3D9SubmitNode` 80e270): `HRESULT hr = E_FAIL;` is what the asm shows. The object jumps from
  either failed `RwD3D9DynamicVertexBufferLock` (80e48a, 80e5a3) and from the index-buffer path's unmet tests (80e572,
  80e57e) straight to the fallback, with no test of hr. VC6 only does that if hr is known to have failed on those
  paths. Without the initialiser, 925 bytes differ. Any failing HRESULT compiles the same, because the threaded jumps
  leave no constant. E_FAIL is the plain one, and an initialiser is the plainest way to write it. The other four parts
  stay.
- **#2805** (`D3D9AtomicDefaultInstanceCallback` 7578c0, its last tag): the out-of-range clamp's
  `startMorphTarget = endMorphTarget = 0;`. The SDK object zeroes the end first. Of the plain texts, the chained
  assignment and the two statements with the end first both give that order, and the start first doesn't. RW writes
  paired zeroes chained, as in `RwCameraCreate` (bacamera.c:709, Android's bacamera.cpp:631). As in fm1's #2129, this is
  a plain text whose order the bytes choose, with nothing invented, so it gets a plain comment.

**Measured, not fixed:**
- **#2167**: RW's void functions end in `RWRETURNVOID()`, which is `return` in a release build (rpdbgerr.h). A closing
  `return;` in Open, in Reset, in the helper, or in all three, with `if (stage)`, still gives the plain form's 410 bytes
  (0x61a against 0x640). A trailing return costs VC6's inliner nothing, so it isn't the two missing units. `!= 0` with
  Open's return matches, as before.
- The SDK headers' macros (rpdbgerr.h, rwplcore.h's vector macros and RwFastRealToUInt32, rwcore.h's D3D9 draw macros)
  have nothing that applies to #2265, #2462, #2668, #3024 or #3039. RwFastRealToUInt32 is the same inline in every case
  of #2265, so it can't tell the three x blends apart. The fallback in #3002 is `_rwD3D9DrawIndexedPrimitiveUPMacro`'s
  body after a SetVertexDeclaration, but that macro is a block statement, so it says nothing about the `FAILED(hr)` test
  around it.
- libGTASA has no CU for any of these files (its driver is OpenGL). The nearest is
  `_rxOpenGLAllInOneAtomicInstanceVertexArray`, and it has no morph-target clamp.

Read only (class A in zsrv's triage, waiting on the maintainer, or measured today by others): #1032, #1772, #2667,
#2975, #3010, #3039 (pad4 at 10:17).
