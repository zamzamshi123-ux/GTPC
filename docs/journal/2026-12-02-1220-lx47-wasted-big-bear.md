# 2026-12-02: Linux port: WASTED at Big Bear's place, every frame captured; GL client arrays after a queue flush (lx47, #4741)

The player saw the world go gray on some frames of the WASTED sequence "behind Grove Street, close to Big Bear's
apartment" (GL, `Renderer=gles2`, RX 5700 XT, 2560x1440, their `gta_sa.set`: effects very high, frame limiter off).
lx35 and lx41 had found nothing in Grove Street itself.

**The place, from the game's data.** `main.scm`'s SWEET1B (Cleaning the Hood) drives to a blip at 2301.07,-1754.40
and plays SWEET1C there (`sweet1c.cut`: csbdup, csbigbearthin, CsDoorBDup), its door camera at 2301.92,-1746.51:
B Dup's apartment, where Big Bear lives. GROVE1 (Beat Down on B Dup) puts its blip at 2293.03,-1795.77. Both are in
`info.zon`'s GAN2 (Ganton), south-west of the cul-de-sac. No enex, water quad or timecycle box is near; the only
attribute zones there are `cull.ipl`'s no-rain strips.

**Runs.** The scene hook (scratch only) plus a death loop: the player put at one of 16 points of a 10 m grid over
x 2280-2330, y -1810..-1735 (both blips inside), the camera let go, killed 200 frames later (health 0, rocket,
molotov, a 60 m fall), every frame from the death to 90 frames after the respawn captured asynchronously (lx41's
GL pixel-buffer ring of the back buffer; Vulkan: the presented swapchain image), and the game's state logged per
frame (camera, fade, far clip, fog, the post effects' colours, lightning, heat haze, the swap count to line frames
up). Each frame's world area was checked for a one-frame jump against both neighbours.

| renderer | GPU | weathers, clock | deaths | frames | unexplained frames |
|---|---|---|---|---|---|
| GL | RX 5700 XT, headless sway, 2560x1440 | rotating (incl. fog, rain 8 and 16), held | 144 | 123,194 | 0 (below) |
| GL | same | LA's 0-4 only, held | 48 | 44,654 | 0 |
| GL | same | from 06:30 running, peds and traffic on | 16 | 12,021 | 0 |
| GL | same | rain (16) at 23:00 | 6 | 4,187 | 0 (4 lightning) |
| GL | llvmpipe, Xvfb, 2560x1440 | rotating | 4 | 760 | 0 |
| Vulkan | RX 5700 XT, headless sway | LA's, held | 16 | 16,876 | 0 |
| Vulkan | same | from 06:30 running, peds and traffic on | 16 | 11,689 | 0 |

Every flagged frame was one of PC's own: an explosion's flash, the heat haze's shifted patches at smog hours, and in
rain at night a frame of a light gray-white world with the HUD and WASTED unchanged: **lightning**.
`CWeather::LightningFlash` was set on exactly those frames (4 of 4 in the rain run), and PC's code sets the ambient
light to white (`lights.cpp`) and the sky to white (`Main.cpp`) on them. Lightning needs both weathers rainy, which
Los Santos's list never has (its one 16 sits between 0s), so it isn't the player's case unless their weather was
forced. Side by side with the Windows build under wine at the apartment (from above at noon and at 07:00, the street,
GROVE1's blip) the port matches (|A-B| of 8x8 means 0.1-0.6).

**Not reproduced**, so #4741 stays open.

**A real race found and fixed (GL ES 2 backend).** A draw from client-side vertices queues the vertices, then the
description (`rqSetVertexDescription`, which calls `glVertexAttribPointer` with pointers into the queue), then the
draw. When the queue fills right after the description, the queue thread flushes: `RQVertexBuffer::SetSafe` copies
the vertices out and moves `curCPUBuffer` to the copy, but GL's attributes keep the old pointers, into the queue that
is reset and written over from the start. The draw comes after the flush and reads its vertices from there. A per-draw
check (scratch) counted about 1,700 such draws in 17,000 frames, all reading intact data, since the main thread
rarely gets back to the end of the queue before the draw runs; with the queue thread held for 3 ms after each flush,
97 of them read data the main thread had already overwritten. `SetSafe` now points the enabled attributes at the copy
while no GPU buffer is bound; with the same stall no draw read a stale pointer (0 against 469). Vulkan copies the
vertices at the draw and has no such gap. Whether this is what the player saw is unproven: corrupted vertices would
show as a wrong draw for one frame, and the timing (a queue thread descheduled right after a flush) fits "sometimes".

Still open: the player's own conditions (their save at 06:35, in CJ's house, real traffic and gang fights), and a
screenshot or recording of a gray frame.

The matching builds are unchanged (port code only).
