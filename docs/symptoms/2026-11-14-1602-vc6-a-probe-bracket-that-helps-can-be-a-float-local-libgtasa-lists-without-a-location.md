# VC6: a probe bracket that helps can stand in for a float local libGTASA lists with no location

Folded into docs/decompiling.md#reads-arguments-and-copies on 2026-11-15.

Family: floats

**Symptom:** a RenderWare draft whose float operand orders (VC6's `[tv<n>+0]` ranks) come closer with a bracket
round one argument, such as `RwV3dScale(&vCOP, &cameraLTM->right, (-camera->viewOffset.x))`, kept as a probe as no
text gave it. Seen in `CameraBuildPerspClipPlanes` (7ee740, bacamera.c): 9 -> 5 instructions with the bracket.

**Try:** the function's locals in libGTASA's DWARF, `[abstract only]` ones included, and the column of that operand's
load in its line table. There a `scale` local had no location, and viewOffset.x was loaded at 252:33, the column of
`x` in `scale = -camera->viewOffset.x;` (`RwV3dScale(&vCOP, &cameraLTM->right, scale);` follows). The named local's
value is the one paren node the bracket gave, and with it the function matched (5 -> 0): a local that clang optimised
away still counts under VC6.
