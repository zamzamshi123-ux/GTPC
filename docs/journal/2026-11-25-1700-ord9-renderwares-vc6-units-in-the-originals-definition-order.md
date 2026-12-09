# 2026-11-25: #3750 (ord9) RenderWare's VC6 units in the original's definition order

**Asked:** ord8's census left 12 functions out of place in four RenderWare units built with VC6 (baimage.c 5,
palquant.c 3, batextur.c 2, bageomet.c 2). ordr (#4113) had found that reorder.py's better orders for them change code.
Find what VC6 does and what text gives the original's order with the same code.

**VC6's rule, measured with scratch compiles of the four files (try-func.py and the object's symbol order):**
- A non-static function is compiled where it's defined, even when it calls a function defined further down. Nothing
  waits, unlike cl 13. In baimage.c `_rwImageOpen` calls `RwImageSetGamma` (the file's last function) and
  `RwImageDestroy` calls `RwImageFreePixels`. Defined at their places, both come out there with the same bytes. Ours had
  `_rwImageOpen` at the end of the file, so it came out last.
- A static is compiled after the first function that calls it out of line, depth first in definition order. Statics
  that are already called by the time their definition is reached come out where they're defined. This is the rule of
  docs/symptoms/2026-11-13-1535-*.
- What changes code is a static that VC6 inlines being defined after its caller. In batextur.c,
  `RwTexDictionaryFindNamedTexture` at its place, ahead of `StringCompare`, calls StringCompare out of line, and both
  it and `TextureDefaultFind` differ. With StringCompare moved too, just ahead of it, StringCompare is inlined
  everywhere again. That was ordr's "the better order changes code".

**Done:** definitions moved, with no body changed:

| unit | moves | out of place |
|-|-|-|
| src/RenderWare/src/baimage.c | `_rwImageOpen` ahead of `_rwImageClose`, `RwImageDestroy` ahead of `RwImageAllocatePixels`, `RwImageApplyMask` ahead of `RwImageSetPath` (with prototypes of the statics `ImageStraightCopy` and `ImageConvertDepth`, which it calls, next to the file's other static prototypes), `RwImageReadMaskedImage` ahead of `RwRGBAToPixel` | 5 to 0 |
| src/RenderWare/driver/common/palquant.c | `LeafAddPixel` ahead of `AllocateToLeaf`, `RepresentativeColor` ahead of `assignindex`, `CountLeafs` after `CalcNodeWeights`. That's rword's order of 2026-11-13, written down then and not applied. The two comments that give it now say it's applied | 3 to 0 |
| src/RenderWare/src/batextur.c | `RwTexDictionaryDestroy` ahead of `RwTexDictionaryForAllTextures`, `StringCompare` and `RwTexDictionaryFindNamedTexture` ahead of `RwTexDictionarySetCurrent` | 2 to 0 |
| src/RenderWare/world/bageomet.c | `GeometryAnnihilate` and `RpGeometryDestroy` ahead of `RpGeometryRegisterPlugin`, `_rpGeometryChunkInfoRead` at the end | 2 to 0 |

Every object now lists its functions in the original's address order. batextur.c's count-fragile `_rwTextureOpen`
(7f3ea0) has every move ahead of it, so the symbols ahead of it are the same set, and it matches.

**Measured:** `link7.py --compare` on origin/main 8d3350de7, 161 to 149 of 11735 functions out of place.

## Gates

On origin/main 8d3350de7 with this: `build.py` `matches`, original 23343eaae1b8ec10, patched equals
config/gta_sa_patched.sha256, `try-func.py --all` 0 failed, `--nonmatching --link-only` built, check-relocation 0
bytes with no pointer, `link7.py --nonmatching --check` 0, `gen-ide.py --check` 0, `check-build-tools.py` 0 problems.

## Learned

- Under VC6, definition order is emission order for non-static functions, and the statics follow their first out-of-line
  caller. So the original's address order gives its definition order directly. The one thing to watch is a static
  VC6 inlines: it has to stay ahead of every caller that inlines it.

Scratch: scratchpad/ord9/ (`emitord.py` lists an object's functions with their ranks in the original, `mvfn.py` moves
a definition, `rwtry.sh`), backed up to ~/.cache/gtasa-maintainer/ord9/.
