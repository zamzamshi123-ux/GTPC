# 2026-12-04: (num1) the events' numbers named (#4452)

The fifth area of the leftover pass on #4452 (inventory on the issue).

## Done

- `Ragdoll/IKChain.h`: `LOOK_AT_DEFAULT_TIME` (2000 ms), the look time most IKChainManager_c::LookAt callers pass,
  beside #4611's `LOOK_AT_DEFAULT_SPEED`, `_BLEND_TIME` and `_PRIORITY`. Invented, marked `real name unknown`.
- Events.cpp's and EventHandler.cpp's 23 LookAt calls with that time use it.

## Decided

- Events.h's event priorities (the seventy GetEventPriority bodies) and the classes' GetLocalSoundLevel loudnesses stay
  numbers, with a comment each: every one is its class's own value, named by its getter, as Android writes them.
- EventHandler.cpp's ducks keep `0x967f`, which their comments already explain (PC's where Android has 0xffff).
- EventHandler.cpp is count-fragile (4c2610); the names expand to the same literals, so its count is unchanged
  (count-windows gate).

## Next

- The other areas in #4452's inventory.
