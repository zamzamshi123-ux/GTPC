# 2026-11-30: (mint) magic numbers: the events (#4544, part of #4452)

## Done

- `Event/Events.h` gains 26 defines, all marked `// real name unknown`:
  - the sound events: `EVENT_SOUND_DEFAULT_RANGE` (1000, GetSoundLevel's range with no position), CEventSoundQuiet's
    `SOUND_QUIET_MIN_LEVEL` (30), `SOUND_QUIET_REPEAT_TIME` (2000) and `SOUND_QUIET_MIN_RISE` (3), and CEventSoundLoud's
    `SOUND_LOUD_MIN_LEVEL` (70);
  - `ACQUAINTANCE_INFORM_IN_VEHICLE_DELAY` (5000), `GUNSHOT_SENSE_RANGE` (45), `VEHICLE_COLLISION_MIN_FACING_DOT`
    (0.35), `KNOCKDOWN_WEAPON_DAMAGE` (50), `ATTRACTOR_LOOK_AT_TIME_MIN/MAX` (2000, 4000),
    `VEHICLE_ON_FIRE_RANGE_SQR` and `PANICKED_PED_RANGE_SQR` (100);
  - CPedDamageResponseCalculator's `HAVOC_MIN_DAMAGE`, `DAMAGE_BLEEDING_FRAMES`, `PLAYER_DAMAGE_MULT` (0.33),
    `FRIENDLY_DAMAGE_MULT` / `_MAX` (0.1, 12.5), `FALL_OUT_OF_CAR_MIN_HEALTH` and `PAIN_LOW_MAX_DAMAGE` /
    `PAIN_LOW_MIN_HEALTH`;
  - CEventPotentialWalkIntoFire's radii `FIRE_WALK_RADIUS_SMALL/MEDIUM/LARGE` and `FIRE_WALK_RADIUS_MARGIN`.
- Existing names in Events.cpp: TaskBasic.h's `PED_LOCAL_DIR_*` for every `m_iPedHitDir` case and comparison, and
  HierarchyIds.h's `PED_HEAD`, `PED_UPPERARML/R` and `PED_UPPERLEGL/R` for ComputeBodyPartToRemove's body parts.
  Events.cpp now includes TaskBasic.h, last; the build still matches.

About 85 literals.

## Decided

- Android's text has the literals, and libGTASA's DWARF names none of them, so every new name is ours.
- The events' GetEventPriority and GetLocalSoundLevel bodies keep their literals: each is one event's own value, and
  the function says what it is. Naming 70 priorities one by one would add nothing.
- CEventKnockOffBike's `m_nDirn` cases stay numbers: its 0 gives the back fall, so it isn't numbered like
  `PED_LOCAL_DIR_*`.

## Next

- For other owners: `CPad::DisablePlayerControls`'s bits (0x1 camera, 0x4 garages, 0x8 ped code, 0x20 script, 0x40
  phones, 0x80 cutscenes, 0x100 short cut) are bare in Pad.h; CEventScriptCommand's `& 0x20` waits for a name there.
  IKChainManager's LookAt is called about 35 times with `0.25f, 500, 3` (speed, blend time, priority), which want
  names in IKChain.h (Ragdoll/).
- Left in Events.cpp: the knock-down and knock-off-bike forces and offsets (one-off physics tuning), the TweakFloats
  (already named), and the `& 7` chances.
