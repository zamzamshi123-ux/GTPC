# Stencil shadows, part 1

## Done

- Started `src/Game/Renderer/StencilShadows.cpp` for the PC's stencil shadows at 70f890 to 711eb0, which
  `config/functions.csv` files under Sprite.cpp (#300). Android doesn't have them, so they're written from the asm. 19
  match:
  - the shared buffer helpers (`sub_70F8F0`, `sub_70F900`, `sub_70F930`) and the two flushes (`sub_710C20`, `sub_710cc0`);
  - `sub_70f9b0`, which says whether stencil shadows are on (FX quality medium and a 32-bit frame buffer), and
    `sub_70F950`;
  - `InitUnknownRenderingSubsystem`, which links the 64 `CStencilShadowObject`s at c6a198 into the free list;
  - the light direction setters (`sub_710AF0`, `sub_710b50`), the list functions (`sub_710ba0`, `sub_710bc0`,
    `sub_711390`, `sub_7116E0`, `sub_711730`), and `CStencilShadowObject::Init` and `Shutdown`;
  - `CStencilShadows__Process`.
- The array at c6a198 stays `extern`: its constructor and destructor (`dummy_70F8D0`, `nullsub_144`) are handed to
  `__vector_constructor` by a static initializer, and defining it would add initializer sections that don't link yet.
- `InitUnknownRenderingSubsystem` and `CStencilShadows__Process` return `bool` here (both end in `mov al, 1`). Game.cpp
  still declares them `void`. Its aliases send those names to the same labels.

## Learned

- `sub_70F950` needed the `!` of `!GetIsVisible()` inside an inline of its own, and the object flags read through
  inlines too ([extended symptom](../decompiling.md#conditions-switches-and-branch-layout-flow)).
- `Process` passes `ListEntities` a flag through a `push 0` / `push 1` branch. `x != 0` and both ternaries gave `setne`,
  and only an if/else of two calls matched.

## Left

- `sub_70fa70`, `sub_70fae0`, `someShittyCrash_afterCarBlownUp`, `sub_710d50`, `sub_7113b0`,
  `CStencilShadows__ListEntities` and its two static helpers (`sub_711160`, `sub_7111f0`).
- The constructor and destructor copies (`dummy_70F8D0`, `nullsub_144`, `sub_70F990`, `nullsub_449`, `sub_711EB0`) and
  the cross product `sub_70F890`.
