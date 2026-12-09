# Read a DWARF local's location before calling it unused: one with a range is used, and the rows give its uses

Family: locals

**Symptom:** a payment or an untag adds a local that libGTASA's DWARF declares and the text doesn't use, with a
comment saying it's "the DWARF's, without a location". Android has it as an unused declaration too. c51 (#4076)
paid Camera.cpp with `CMatrix *pMat;` in `CCamera::SetCameraUpForMirror` that way, from Android's unused
`CMatrix *pMat;` (its Camera.cpp line 9949).

**Try:** print the local's `DW_AT_location` before writing "unused". doc38's `bvloc.py` (in
`~/.cache/gtasa-pc/fm/doc45/kit/`, over aud34's cached dump) prints `no location` for a local with none, and its
ranges otherwise. For `_ZN7CCamera20SetCameraUpForMirrorEv` it gives `pMat @13341: [+12,+164) DW_OP_reg5 R5`, so pMat
lives in R5 for the whole body. Its declaration line, 13341, is the inlined `GetMatrix` call's line. Then the rows
give the uses with their columns:

- `+c 13342:23` and `+12 13342:23`: the copy at the `=` of `StoreMatrixForMirror = *pMat;`.
- `+1c 13345:10` and `+20 13345:8`: the second copy, `*pMat = m_matMirror;`, with the source operand first.

aud46 (#4079) wrote it that way (Camera.cpp:6581-6584): `CMatrix *pMat = &GetMatrix();`,
`StoreMatrixForMirror = *pMat;` and `*pMat = m_matMirror;`. It gives the same bytes, as PC keeps `&m_cameraMatrix` in
`edi` either way, and the same count, as it's still one local, so c51's payment stands. Android's unused declaration
is its own simplification. So "the DWARF has it" isn't enough to tell an unused local from a used one, and a used one
is the better form for the payment and for the reader.

The other kinds keep their meaning:

- A local with no location whose DIE comes after the formals is a plain unused local.
- One whose DIE comes *before* the formals is a function-local static that clang removed (#3549,
  [11-20-0715](2026-11-20-0715-a-no-location-dwarf-variable-listed-before-the-parameters-is-a-function-local-static-whose-scope-the-dwarf-cant-show.md)),
  such as `ProcessDWBustedCam1`'s `bustedDWFOV2target` (DIE line 7044, Camera.cpp:2689).
- The reverse doesn't hold: a missing location doesn't prove the local was never set (aud25, #3837), so read the
  rows for that too.
