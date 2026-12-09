# VC6 pushes callee-saved registers after an early return in written-out code too, so only labels, argument order, `$T` parameters and frame regions show an expanded copy

Family: calls

**Symptom:** a RenderWare function pushes `ebp`/`esi` (or `ebx`/`ebp`/`edi`) only after its first test's early
return, and that late push is taken as the sign that the code after the test was a static function VC6 expanded there.
vch's first version of
[11-25-1300](2026-11-25-1300-vc6-a-static-referred-to-once-is-always-offered-and-one-referred-to-twice-only-under-175.md)
said so: the copy's callee-saved registers are pushed at the copy's entry, after the caller's early returns.

**Try:** don't read anything into where the pushes are. aud58 (#4133, 2026-11-25; VC6 test files in
`~/.cache/gtasa-pc/fm/aud58/t`, kit `fm/aud58/kit/vc6.sh`) compiled a loop after `if (k == 0) return -1;` four ways:
as a once-called static, written out in a block of its own, written out flat, and as a second static. All four push
`ebp` and `esi` after the return, the same way. In the game, `_rwD3D9DecompressDXT1` (81e720) with its decoder written
out by hand still pushes `ebx`, `ebp` and `edi` after its `yblocks` test, as the expanded static does. VC6 shrink-wraps
the saves past an early return whatever the source shape.

What does tell an expanded copy from the same statements written out (each measured on #2547's three helpers):

- **Labels.** An expanded body's labels are numbered when the caller is compiled, as a copy: DecodeColorBlockDXT1
  written out gives its switch cases `$L81624/26/28/30`, two apart, where the SDK object's, numbered as an expanded
  copy's, are `$L53048` to `53051`, one apart.
- **Argument order.** An expanded call refers to its arguments right to left
  ([11-24-1430](2026-11-24-1430-vc6-an-inlined-call-refers-to-its-pointer-arguments-right-to-left.md)): GetColorBlockColorsDXT1's
  call refers to `col_3` before `col_2`; written out with a flag it's 23 bytes off.
- **`$T` parameters.** An expression argument becomes a `$T` of its own.
- **Frame regions.** An expanded function's locals stay in a region of their own: the palette helper of
  `_rwD3D9ImageFindFormat` (7ffff0) written out in a block is 0x1b6 bytes long against the original's 0x1f0, with no
  `sub esp, 0Ch` frame of its own.

So #2547's three helpers were functions (the labels, the argument order and the frame show it) and stay plain statics.
A late push alone proves nothing.

**Issues:** #2547 stays closed. The rule for the next "was this a function?" question is these four signs, not the
pushes.
