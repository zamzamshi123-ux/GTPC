# VC6 pulls a jump's target up behind the jump, as far as that code's first jump: block order gives statement order

Folded into docs/decompiling.md#vc6s-block-layout on 2026-11-14.

Family: flow

**Symptom:** a RenderWare draft under VC6 has the original's instructions, but the original has an `else` arm (or a whole
path) out of line, further down, jumping back, where VC6 lays it out in line. Three shapes of it, all in
effectPipesD3D9.c:
- the `RwD3D9SetTexture(NULL, 0)` arm of `if (... && baseTexture != NULL) {...} else {...}` sits after the tests of the
  *next* statement (after `usePixelShader = TRUE`'s jump), and jumps back to them
  (`_rpMatFXD3D9VertexShaderAtomicEnvRender`, 816310, and `_rpMatFXD3D9AtomicMatFXEnvRender`, 813a10);
- the first draw's `RwD3D9DrawPrimitive` arm sits after the start of the code that follows the draw, and that code's
  rest is at the end of the function, after two other paths (816310);
- a path that ends in `return` in the draft is, in the original, between the plain path and the code after it, reached
  by `je rest; jmp path` (813a10).

**Try:** read the original's block order as the source's statement order, with one rule: where a block ends in a jump to
code that's later in the function and not fallen into, VC6 lays that code out right behind the jump, up to its first
unconditional jump, and whatever was in between moves down behind it (cl 13's `pull`, docs/decompiling.md#the-block-layout).
A test of a flag whose value is known on a path is threaded away first, which is what leaves code "not fallen into". So:
- an `else` arm found past the next statement's tests means the then-arm jumped over a statement that only it runs: the
  code after the flag's store was a separate `if (flag && ...)` statement after the `if`/`else`, not part of the then-arm.
  `if (cond) { SetTexture(base); useBaseTexture = TRUE; } else { SetTexture(NULL); }` followed by
  `if (useBaseTexture && palettes...) convert;` gives the original's order; the palette test inside the then-arm keeps
  the else arm in line.
- code after an `if`/`else if`/`else` chain whose start is found behind the chain's first arm, and whose rest is at the
  end, was guarded by a second test of the same flags: `if (!usePS && !useMT) { draw } else if (usePS) {...} else {...}`
  then `if (!usePS && !useMT) { blended pass }`. The draw's two arms both jump to the pass, the first jump pulls the
  pass's start up, and the second arm lands behind it. With the special paths ending in `return` and the pass
  unguarded, VC6 moves the whole pass up behind the draw instead.
- the order the tests come in (`jne A; jne B; plain path`) is the `!a && !b` test, with A and B the `else if (a)` and the
  `else`.
All three matched: 813a10 (2144 bytes), 816310 (1904) and, with the fallback as the `else` of `if (bumpTexture != NULL)`,
`_rpMatFXD3D9AtomicMatFXBumpMapRender` (814460, 1408).
