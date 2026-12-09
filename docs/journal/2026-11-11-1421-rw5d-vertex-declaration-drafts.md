# The vertex declaration drafts, after the three that matched

## Done

- `_rpD3D9VertexDeclarationUnInstV2d` (`7555e0`, #341) is closer as a draft (43 bytes off, from 73): with `dst` and
  `src` copied to locals cl keeps its integer-to-float temporaries where the original does, and only the UDEC3 case's
  scheduling is left.
- Notes on `_rpD3D9VertexDeclarationGetStride`'s tries.

## Learned

- The "lea from a fresh load" pattern of four drafts doesn't yield to an index or a copy (symptoms file).
- Per-case returns and walked copies didn't help the big Inst* and UnInstV3d drafts, which cl unrolls or gives
  another frame.

## Next

- `_rpMatFXD3D9VertexShaderAtomicEnvRender` and `DualRender` (`816310`, `816a80`) are still in asm.
