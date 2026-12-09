# 2026-11-12: Similarity sweep, dc4 part 2: a file's own static copy

**Done:** 1 matches.

- `GetFXMatEnvTexture` (5d89d0, listed in #226 under clouds.cpp, between CustomCarEnvMapPipeline.cpp's functions):
  CustomCarEnvMapPipeline.cpp's copy, made `static` as Android has it and as CustomBuildingDNPipeline.cpp's and
  CustomBuildingPipeline.cpp's already are. As `inline` it read its argument from the stack, where the original reads it
  from `eax`. Nothing refers to the copy, and `SetFxEnvTexture` still inlines it.

**Learned:** see [the symptom](../decompiling.md#the-build-the-tools-and-the-toolchain-tools):
earlier sweeps passed over this one because its name was already matched in other files.

**Decided:** left the rest of that sweep's single-name hits: copies of header inlines whose name is matched elsewhere
(`CVector2D::operator=` at 6672f0 in TaskGoTo.cpp's run, `SetDNBalanceParam` at 700c80), as a second copy of one inline
can't be recorded; `ret`-only slots and one-instruction getters, which many names fit; and slots in claimed or dc2's
areas (script.cpp's run in color.cpp's slots, Events.cpp, Automobile.cpp's `GetDisk` at 6a0460, `5d8060`-`5d8090` in
zsrv's open #1910).

**Next:** nothing more from the sweep in these units.
