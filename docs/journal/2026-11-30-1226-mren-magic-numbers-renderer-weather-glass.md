# 2026-11-30: (mren) magic numbers: weather, glass, skidmarks, birds, fluff, water cannons, wind (#4542, part of #4452)

## Done

All in the owning headers, about 200 literals behind 86 `#define`s. Every name is invented and marked
`// real name unknown`: Android's headers have none of these (they have only the ones already here: `NUM_WATERCANNONS`,
`MAX_NUM_BIRDS`, `NUM_WINDMODIFIERS`, ...).

- `weather.h`: the region look-up's frame mask, the heights above which the weather list stops and no rain falls, the
  rain and sand storm change rate, lightning's flash and thunder timings, `NUM_WIND_VARIATIONS` (Update's two tables and
  their `% 16`), the sand storm's wind, the streams after rain, the rain streaks' recycle distance, placement and
  scatter, and the tunnels' light distance and change rate. `Windyness[23]` is `Windyness[WEATHER_LAST]`.
- `glass.h`: `NUM_GLASS_PANES` (45), `NUM_GLASS_ENTITIES` (32), the 5 pane triangles, the temporary buffers' shattered
  and reflection parts (vertex 1024 / index 2048, vertex 1536 / index 3072), the panes' gravities, repetitions and
  delay, the impulses and explosion distances, BreakGlassPhysically's interval and HasGlassBeenShatteredAtCoors's search.
  That function's sector maths is World.h's `SECTOR_FROM_COORD` and `NUM_SECTORS_X/Y - 1` (the same expressions).
- `skidmarks.h`: `NUM_SKIDMARKS` (32), `NUM_SKIDMARK_POINTS` (16), the short/medium/long fade and removal times, the
  point interval, the height above the ground and the texture's V per point.
- `birds.h`: the vulture cap, each type's range, the creation frame mask and hours, the seagulls' water distance, the
  gliding flap time, the half-bird's 8 vertices and 30 indices, and the shot sphere.
- `fluff.h`: the plane trails (count, points, point interval and life) and the escalators (count, steps, step lengths,
  speeds, activation distances and the free objects it keeps). The steps' `ObjectCreatedBy = 5` is Object.h's
  `GAME_OBJECT`.
- `watercannon.h`: the jet's 3 quads (index and vertex buffers, loops, the draw call), the drop interval, gravity, the
  fires' radius and strength, PushPeds' frame mask and distance, and the longest segment drawn.
- `windmodifiers.h`: the register range and the helicopter's wash (height offset and range, full and fade distances,
  strength).

## Left

- Colours, UVs, random jitters (`& 31`, `& 127`), the plane trails' orbits, corona ids and hours (fluff.cpp's Update),
  the weather regions' boundaries, the traffic lights' and rainbow's hours, and floats that only appear as a different
  type from their integer twin (glass.cpp's `MIN(500, ...) / 500.0f`, the shattered alpha `140` / `140.0f`, the plane
  trails' `30000.0f`), and the lightning duration's `20u` / `20`.
- glass.cpp's buffer-full tests (`>= 2041`, `>= 1020`, `>= 3065`, `>= 1532`): one short of each part's end, not a
  readable expression of the part bases.
- clouds.cpp and PostEffects.cpp follow in a second PR.
