# 2026-12-01: Linux port: DirectSound's software-3D pan law in dsound_openal.cpp (lx42, #4771)

**Done:**

- `dslevels.cpp` got 21 more cases: azimuths 22.5°, 67.5° and 135°, elevations from 10° to 80° up and 45° down,
  distances from 0.5 m to 4 m, and a source at the listener. They were measured on the user's laptop (Windows 11,
  software 3D, stereo wide speakers) with the same program and WASAPI loopback, as win1 measured the first eight
  (#4770).
- The law fits all 28 3D cases within 0.2 dB. It is constant power at -4.8 dB, the right channel taking (1 + t) / 2
  and the left (1 - t) / 2. t is the tangent of half the horizontal azimuth, x / (h + |y| + 0.0183 |z|), scaled by
  h / 2.5 within 2.5 m horizontally. See docs/linux-port.md, Real Windows results.
- `dsound_openal.cpp` pans the 3D buffers itself (`PanGains`). A mono buffer is given to OpenAL Soft as stereo floats
  on direct channels, with its gains per channel ramped across each mixer block. The port keeps the listener's
  position, orientation and roll-off (DirectSound's inverse law from 1 m when it isn't 0) instead of OpenAL's
  listener. With EAX, the -4.8 dB is a filter on the dry path, so the reverb send keeps its level. A 2D mono buffer now
  plays at unity, as on Windows. The game's stereo 2D buffers are unchanged, and a stereo 3D buffer is refused, as
  DirectSound refuses it.
- `dslevels.py` on the port: every case within 0.2 dB of Windows (the eight first cases: ahead -7.8 / -7.8, 90°
  silent / -4.8, 45° -10.1 / -6.3, 1 m to the right -10.0 / -6.4).

**Learned:** the narrowing near the listener is in the horizontal distance, not the 3D one: 90° right and 45° up at
2 m pans as 1.41 m, and 80° up at 10 m as 1.74 m. It acts at any azimuth (45° at 1 m and 2 m). Elevation alone pans
nothing (above is as ahead), and a source to the side and above isn't fully in one channel: hence the |z| term. With
only DirectSound's default minimum distance (1 m) measured, the 2.5 m can't be told apart from 2.5 × the minimum
distance. The game never sets one.

**Next:** nothing on the pan. #4735 still has the gamma ramp by eye, the post effects and an underwater scene.
