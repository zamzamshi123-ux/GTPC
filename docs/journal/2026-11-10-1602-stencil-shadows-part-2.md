# Stencil shadows, part 2

## Done

- Four more of the stencil shadows (#300) match in `src/Game/Renderer/StencilShadows.cpp`, written from the asm:
  - `CStencilShadows__ListEntities` (711760). It drops the shadows that are no longer wanted and gives the vehicles,
    buildings and objects within 50 of the camera theirs: vehicles get type 2 and the rest type 1, up to the 64 there
    are.
  - Its two static distance helpers, `sub_711160` and `sub_7111f0` (identical, one for each type).
  - `sub_7113b0`, the shadows' render, which `Main.cpp` calls: the volumes go into the stencil buffer twice, front faces
    counting up and back faces down, then a rectangle over the screen darkens what's non-zero, by the time cycle's
    shadow strength.
- `sub_710d50`, which draws every volume for `sub_7113b0`, is a draft. It has the same instructions as the original, with
  the colour stores scheduled after the positions.
- `ListEntities` is a FAKEMATCH (#1525): `sub_710ba0` is a wrapper in `#pragma auto_inline(off)` around an inline the
  other callers use, and the sector pass is a `__forceinline` helper.

## Learned

- [One call of an inlined function stays a call](../decompiling.md#calls-and-inlining-calls).
- [A value multiplied in twice wants two compound assignments](../decompiling.md#floats-floats).
- [A global read at an offset accepts with the wrong label](../decompiling.md#the-build-the-tools-and-the-toolchain-tools):
  only `try-func.py --all` caught it.
- `ListEntities` needed an if/else round the clean-up pass and nested ifs for the free-list checks. With early
  `return true`s, cl shrink-wrapped the clean-up pass to save `esi` alone.

## Left

- `sub_70fae0` (a vehicle's shadow volume, 2096 bytes with a `CMatrix` local and an EH frame) and its static edge
  toggle `sub_70fa70`, which is emitted only with a caller in the file.
- `someShittyCrash_afterCarBlownUp` (710310, the same for type 1, 2016 bytes).
- `sub_710d50`'s store order.
