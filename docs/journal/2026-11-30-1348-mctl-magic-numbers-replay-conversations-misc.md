# 2026-11-30: (mctl) magic numbers: replay, recordings and the smaller Control units (#4545, part of #4452)

## Done

- `Control/replay.h`: 109 defines: the packet types (0 to 19) and sizes, the frame's sizes and buffer spare, the
  packed anim, angle, speed, door and lighting scales, the flag bits, the camera modes and the look-around tuning.
  Existing names: `ANIM_STD_IDLE`, `MAX_WHEELS`, `PEDTYPE_PLAYER1`, `POOL_INDEX_SHIFT`, `CLOTHES_MAX_MODELS/TEXTURES`,
  `NUM_GANGS`, `MODEL_SPECIAL01`/`MODEL_CUTOBJ01`/`MODEL_MALE01` and `REPLAY_NUM_BUFFERS`.
- `Control/record.h` (6) and `Control/remote.h` (2): the recordings' and the remote-controlled cars' sizes and timers.
- `Control/conversations.h` (59): the conversations' and the ped-to-player talks' timers, ranges and offsets
  (`BONETAG_HEAD` for LookAt's bone).
- `Control/phones.h` (15), `onsctime.h` (5, `NUM_ONSCREEN_COUNTERS` and the timers' sizes), `entryexits.h` (28: the
  quad tree, stack, markers and fades), `setpieces.h` (15, its coordinates' scale in the inlines too),
  `stuntjump.h` (9, `BIG_MESSAGE_5/6` for its rows) and `tag.h` (2).

All new defines are invented and marked `// real name unknown`: Android has only literals there, and its names were
already in PC's headers. `ENTRYEXIT_TITLE_LENGTH` and `ENTRYEXIT_OPEN_ALL_DAY_SHUT_TIME` (mren's names for the title's
8 and an all-day entry exit's `shutTime = 24`) are also in Renderer/2DEffect.h (#4584), identically.

## Decided

- The replay's FAKEMATCH probe and matrix loops in PlayBackThisFrameInterpolation, the `.bss` placeholders and the
  packets' member arrays stay as literals; the 0x4/0x8 sizes are spelt as FindSizeOfPacket spells them.
- AddMessage's colour arguments, the conversations' car-topic vehicle lists (carctrl.h isn't included there) and
  entryexits' ped model arrays (ModelIds.h isn't included) stay.

## Next

- specialfx.h could name CBulletTraces' 16 traces for replay.cpp's two loops.
- hud.cpp's `i < 4` over the counters could use `NUM_ONSCREEN_COUNTERS`.
- `PHONE_EXTINGUISH_RANGE` = gamelogic.h's `RESTART_EXTINGUISH_RANGE`, `STUNTJUMP_SPEED_SCALE` = script.h's
  `SCRIPT_SPEED_SCALE`, `ENTRYEXIT_WORLD_HALF_SIZE` = ColStore.h's `COLSTORE_WORLD_HALF_SIZE`: one name each later.
