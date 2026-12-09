# 2026-12-01: Linux port: DirectSound's 3D levels and panning measured on real Windows (win1, #4651, #4735)

**Done:**

- `port/linux/tools/dslevels.cpp` is one program for both sides. It makes the game's DirectSound calls:
  `InitialisePrimaryBuffer`'s listener, AEStaticChannel_PC's software 3D buffers, white noise at -30 dBFS. Its
  Windows build (mingw) measures the output by WASAPI loopback inside the program, so no recorder was needed (no
  ffmpeg download, no Stereo Mix, no device or volume setting touched). Its Linux build runs on the port's
  `dsound_openal.cpp`, and `dslevels.py` measures OpenAL Soft's wave writer.
- Results are in docs/linux-port.md, Real Windows results. DirectSound's software 3D is constant power at -4.8 dB:
  -7.8 / -7.8 ahead and behind, silent / -4.9 at 90°, -10.1 / -6.3 at 45°. The port is 3.3 dB louder ahead and
  4.9 dB louder at the side, nearly hard-panned at 45° (-22.5 / 0), and the same behind. A mono 2D buffer is unity
  on Windows and -4.5 dB in the port (direct channels). The game's 2D buffers are stereo, so the game isn't affected.

**Learned:** lx21's figures (-5 dB ahead, -0.8 / -15.3 at the side) don't reproduce with this like-for-like
program on the same OpenAL Soft. This table replaces them for the comparison.

**Next (#4735):** give `dsound_openal.cpp`'s 3D sources DirectSound's pan law: -4.8 dB constant power, a sin/cos
split reaching one channel at 90°, no front/back difference, and narrower inside the minimum distance.
