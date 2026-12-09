# Bracketed normal decompression fixes two scheduler-node FAKEMATCHes and breaks ProcessColModels

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** two collision-plane users match only with bracket pairs that add `#615` scheduler nodes:
`CCollision::SphereCastVersusVsPoly` (415cf0, #2213) needs 4 nodes ahead of V[0]'s decompression, and
`CGlass::CarWindscreenShatters` (71c2b0, #2214) needs 3 on its first dot products. Both read the plane's normal through
`CColTrianglePlane::GetNormal`, which calls `DecompressNormalFloat` three times.

**Try:** brackets in the header, in the style `CompressedFloat.h` already uses for `(i / 8.0f)` and `(cv.x / 128.0f)`:
`return (i / 4096.0f);` in `DecompressNormalFloat` makes 71c2b0 match with Android's unbracketed text, and adding
`return (m_compressedNormalOffset / 128.0f);` in `GetNormalOffset` makes 415cf0 match with Android's text too. Every
other matched function still matches except `CCollision::ProcessColModels` (4185c0), 8 bytes off: the three brackets of
its own `GetNormal` call (line 2659) add three C2 temporaries, so the strength-reduced pointers of the B-spheres
`TestSphereBox` copy go from tv3367/3416 to tv3370/3419 and its z sum turns round (the commute hash keeps the number
mod 4, the higher one first). It needs +1 or -3 more temporaries. ProcessColModels' own Android-form knobs (Android's `i`
for the `k` counter, the unbracketed wheel test, `m_nNoOfDisks > 0`, the nested `nNoOfCollisions` test, `pPlanesA`,
the SetDataA order, Android's unbracketed TestSphereBox, 50-odd combinations) don't land it: the nearest is `i` +
unbracketed wheel test + `> 0`, 1 byte (`jle` for the original's `je`). So the header form is probably the original's,
but it can only go in with a re-tuned ProcessColModels.
