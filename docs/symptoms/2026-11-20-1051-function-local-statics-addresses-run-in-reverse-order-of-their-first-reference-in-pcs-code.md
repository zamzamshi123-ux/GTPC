# Function-local statics' addresses run in reverse order of their first reference in PC's code

Family: data

**Symptom:** a function has two or three labelled `.data` values that are its own statics, and you want their
addresses to tell you which DWARF name goes with which value, or the order they were declared in.

**Try:** don't read the declaration order from the addresses. In all four functions with several statics that aud5
(#3575) checked, the address order is the reverse of the order in which PC's code first references them: the first one
referenced sits highest. Read from the compact exe:

| function | references in code order | DWARF declaration order |
|---|---|---|
| `NewTileRendererCB` (53d950) | 53dd36 `fld [8cd4d8]` (2.0), 53dd3c `fmul [8cd4d4]` (2^-24) | gDegreeShadowZBufferFix 1993, smallestZUnit 1994 |
| `RenderScene` (53df40) | 53e032 `fld [8cd4f0]`, 53e038 `fmul [8cd4ec]` | gBufferFixAmount 3278, smallestZUnit 3283 |
| `CPhysical::ApplyFriction` (545980) | 5462e7 `fld [8cd7cc]`, 5462ed `fmul [8cd7c8]`, 5462fc `fld [8cd7c4]` | MULT 4139, DOTPROD 4140, SPEED 4141 |
| `Process_DW_PlaneSpotterCam` (51c250) | 51c321 `[8ccd94]`, 51c358 `[8ccd90]`, 51c372 `[8ccd8c]` | numAttempts 18309, gMaxHeightDiff 18311, planeSpotterTrans 18312 |

That reference order is cl's: our `smallestZUnit * gDegreeShadowZBufferFix` loads gDegreeShadowZBufferFix first, and
`DOTPROD * SPEED` loads 8cd7cc first. So when ApplyFriction's addresses match the declaration order, that comes from the
order of its uses and is no evidence for the declarations. Which of DOTPROD and SPEED holds 0.707 and which 0.2 rests on meaning alone (0.707 is
cos 45 degrees, a dot-product bound). libGTASA's folded bound, 0x3e10cb2a, is exactly `0.707f * 0.2f`, so SPEED is a
real factor there too. aud5 corrected Physical.cpp's comment to say so. Name such statics by value and meaning, as
[11-20-0717](2026-11-20-0717-a-same-bytes-build-doesnt-test-function-local-statics-order-and-the-originals-isnt-declaration-order.md)
already says. Our build places each static by its `config/data` row, so it can't test any of this.
