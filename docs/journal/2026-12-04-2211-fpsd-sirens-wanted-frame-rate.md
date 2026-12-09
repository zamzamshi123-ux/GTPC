# 2026-12-04: sirens and the HUD's flashes go as at 25 fps at every frame rate (GTA_FIXES, fpsD, #4956)

Part of #4427, item 28 of #4956's list: a player reports that above PC's limit the "police sirens sound and look odd"
and "the wanted stars under your health bar flash extremely quickly when your wanted level changes". The reference for
these fixes is 25 fps.

**Measured.** A scratch block added to `scene-hook.patch` (not committed), on the headless i386 port at Grove Street,
the rate held by a wait in the frame; uncapped is this machine's ~4,500-5,500 fps. Same code as PC.

- Wanted stars: the level set to 1, and later to 3; `CHud::DrawWanted` called every frame (the headless port draws no
  frame) and star 0's yellow logged. Flashes a second during the 2 s flash after a change:

  | rate | PC | fix |
  | --- | --- | --- |
  | 25 fps | 3.0 | 3.0 |
  | 30 fps | 3.5 | 3.0 |
  | 60 fps | 7.5 | - |
  | 140 fps | 17.0 | 3.0 |
  | 300 fps | 37.0 | 3.0 |
  | uncapped | 554-666 | 3.0 |

- The player's siren: CJ warped into a police car (`copcarla`), the horn held for 40, 80, 120, 160, 200 and 300 ms of
  game time, 2 s apart (the pad's `ShockButtonL`); whether the siren switched:

  | rate | PC: taps that switch it | fix |
  | --- | --- | --- |
  | 25 fps | 40, 80, 120 ms | 40, 80, 120 ms |
  | 30 fps | 40, 80 ms | 40, 80 ms |
  | 60 fps | 40 ms | 40, 80, 120 ms |
  | 140 fps | none | 40, 80 ms |
  | 300 fps | none | 40, 80 ms |
  | uncapped | none | 40, 80 ms |

  A tap that doesn't switch it plays the fast siren for as long as the horn is held. (120 ms is the edge: three 40 ms
  slots or four, by where the tap falls.)

- An AI police car, stopped, its siren on, for 60 s of game time: its fast siren's bursts (`m_cHorn` set to 45):

  | rate | PC: bursts, each | fix: bursts, each |
  | --- | --- | --- |
  | 25 fps | 5-9, 1.5-1.8 s | 3-7, 1.6-1.8 s |
  | 140 fps | 62, 0.22 s | 3, 1.8 s |
  | 300 fps | 81, 0.14 s | 8, 1.7 s |
  | uncapped | 267-1025, 0.02-0.03 s | 4-18, 1.5-1.8 s |

**Cause.** Three counts of frames:
- `FLASH_EVERY_N_FRAME(n)` (dma.h) is the frame counter's bit `n`, so every HUD flash (the wanted stars, the low
  health, armour and breath bars, the radar, the timers and counters, a rampage's timer, the airstrip blips) and the
  menu's user-track scanning bar go with the frame rate;
- `CPad::Update` keeps the horn in a history of the last 5 frames, and `CVehicle::ProcessSirenAndHorn` switches the
  siren on a tap of 1 to 3 of them; held longer it's the fast siren. At 140 fps 3 frames are 21 ms;
- an AI car's horn counter `m_cHorn` (a honk, or a police car's fast siren) counts down a frame at a time
  (`ReduceHornCounter`), `CCarAI::UpdateCarAI` starts a police car's fast siren on 1 frame in 256, and
  `PlayCarHorn`'s wait between honks counts frames: the bursts get shorter and more frequent with the frame rate, a
  flutter between the two sirens uncapped.

**The change.** Under `#if defined(GTA_FIXES)`, each count is of PC's 25 fps frames, 40 ms of a clock:
`FLASH_EVERY_N_FRAME` takes the pause-mode clock's 40 ms (`FLASH_FRAME_MS`; it runs in the menus too); the horn history
moves on one slot on a frame that starts a new 40 ms of the game clock (`PAD_HORN_HISTORY_SLOT_MS`), the slot held if
the horn was on in any of its frames, and the siren's tap is taken on that frame only; `ReduceHornCounter` (car and
bike), `PlayCarHorn`'s wait and the fast siren's 1 in 256 go on such frames only (`HORN_COUNT_INTERVAL_MS`). At 25 fps
nothing changes. The menu's scanning bar moves a pixel a frame while its flash is on, as PC's does, so it still goes
with the frame rate; only its on and off are 25 fps's now.
