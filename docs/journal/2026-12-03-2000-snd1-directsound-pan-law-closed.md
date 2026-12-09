# 2026-12-03: DirectSound's pan law checked again, and #4735 closed (#4735, snd1)

#4735's "Left" list still named DirectSound's pan law, but lx42 had done it in #4775 (#4771): `dsound_openal.cpp`
pans the 3D buffers itself (`PanGains`), fitted to 28 cases measured on the laptop. `dslevels.py` on OpenAL Soft's
wave writer, run again on main after #4846 touched the file, gives the same column to 0.1 dB (L / R, dB against the
source; Windows from win1's and lx42's runs):

| case | Windows DirectSound | port before #4771 | port now |
|---|---|---|---|
| 2D mono, 0 mB | 0.0 / 0.0 | -4.5 / -4.5 | 0.0 / 0.0 |
| 3D ahead, 10 m | -7.8 / -7.8 | -4.5 / -4.5 | -7.8 / -7.8 |
| 3D 90° right, 10 m | silent / -4.9 | silent / 0.0 | silent / -4.8 |
| 3D 90° left, 10 m | -4.9 / silent | 0.0 / silent | -4.8 / silent |
| 3D 90° right, 1 m | -10.0 / -6.3 | silent / 0.0 | -10.0 / -6.4 |
| 3D behind, 10 m | -7.8 / -7.8 | -7.9 / -7.9 | -7.8 / -7.8 |

The gamma ramp, #4735's other item, was judged fine by eye by the user today, so nothing is left on #4735.

The user also heard a sound now and then swap from one speaker to the other. A harness on `dsound_openal.cpp` and the
wave writer (back-to-back short sounds on new buffers in the game's order, alternating sides; jitter at the listener;
an orbit; a still source at 0.36 m) gives steady sides in every 5 ms block, and a `SetPosition` trace of a 150 s game
run has no audible-range sound whose pan jumps between frames. Not reproduced. The one difference from PC's software
path is EAX's reverb on EFX (#4631), whose tail comes from both speakers, alternating by a few dB from block to block,
as loud as the dry sound at a Room of 0 mB. `GTASA_PORT_EAX=0` tells whether that's what is heard. Notes in
docs/linux-port.md (Real Windows results).

Side find: during the intro some sounds are positioned thousands of metres from the camera, so they swing round as it
turns. They're silent at that distance (`GetDistanceAttenuation`), and PC's code does the same.
