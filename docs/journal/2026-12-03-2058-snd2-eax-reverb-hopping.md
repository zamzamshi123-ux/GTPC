# 2026-12-03: EAX's reverb no longer makes sounds hop between speakers (#4923, snd2)

The user's A/B settled #4923's cause: with `GTASA_PORT_EAX=0` no sound hopped from one speaker to the other, and with
EAX on (the default) they did, NPC voices mostly. A harness on `port/linux/audio/dsound_openal.cpp` and OpenAL Soft's
wave writer (a voice-like sound, 140 Hz with syllables of 180 ms and gaps of 80 ms, through `EAXDirectSoundCreate8`
with PC's listener and EAX calls, positions set every 7 ms with a running bob of 15-20 cm) shows two faults, both in
the reverb, none in the direct path:

- **The reverb was 7.8 dB too loud.** EAX's Room is the reverb's level against the source's direct path. The send
  left out the -4.8 dB of DirectSound's software 3D that the dry path had (a filter on the dry path only, from #4771),
  and OpenAL Soft feeds a stereo source's two channels into the reverb at ±30°, where for a sound ahead they add in
  phase (+3 dB). The 3D samples carry the -4.8 dB again (the dry filter is gone) and the send takes 1/√2, so a sound
  ahead sends at its dry level exactly and one at 90° 1.9 dB under it.
- **The tail swung between speakers.** OpenAL Soft's reverb tails are decorrelated (L/R correlation 0.53 for a burst
  in ROOM). In 5 ms blocks a voice's tail goes 7.5 dB to one side and 6.9 dB to the other within 30 ms, so between
  syllables (and footsteps), where the tail is all there is, the sound seems to jump. The game's presets have no echo
  depth and no modulation depth (UNDERWATER aside), and the pans are zero, as in EAX. Neither the game's per-frame
  positions nor the running jitter affects it: a still source's tail swings exactly as one jittered 20 cm a frame.
  Both tails' pans are now focused 0.7 towards the front (`GTASA_PORT_EAX_FOCUS`, 0 to 1; 0 is EAX's full width).
  On the port's stereo output that brings the channels together (correlation 0.98), with the presets' levels, delays
  and decays unchanged. Focus 0.5 (0.92) and 0.6 (0.95) still left up to 4 side changes per case.

Gaps between syllables, blocks within 40 dB of the direct sound: level against the direct sound, blocks more than 3 dB
to one side, and side changes in 1.3 s (r: 10 m at 90° right; c3: 3 m ahead; c1: 1 m ahead):

| case | before | after |
|---|---|---|
| r10 GENERIC, Room 0 | -2.7 dB, 46/108, 8 | -6.1 dB, 1/108, 0 |
| r10 ROOM -1000 | -13.8 dB, 44/87, 6 | -17.1 dB, 0/76, 0 |
| 3 m right, 1 m ahead, LIVINGROOM -1200 | -25.3 dB, 37/62, 5 | -29.6 dB, 0/52, 0 |
| c3 ROOM -1000 | -11.8 dB, 31/89, 6 | -15.4 dB, 0/85, 0 |
| c3 LIVINGROOM -1200 | -24.6 dB, 32/62, 2 | -29.2 dB, 0/54, 0 |
| c3 ROOM -2000 | -20.3 dB, 30/71, 6 | -24.1 dB, 0/63, 0 |
| c3 STONEROOM -3000 | -28.0 dB, 46/108, 6 | -32.1 dB, 0/96, 0 |
| r10 HANGAR -3000 | -27.8 dB, 43/108, 11 | -32.4 dB, 1/108, 0 |
| c1 ARENA -2000 | -17.9 dB, 38/108, 8 | -21.9 dB, 1/108, 0 |

The direct sound: at 90° right the left channel's median during a syllable went from 12.9 dB under the right (the
reverb's share) to 20.7 dB under. With 15-20 cm of jitter a frame, random or bobbing, at the listener, 1 and 3 m
ahead and 1 and 2 m behind, EAX on or off, every 5 ms block of the direct sound is within 0.5 dB of the middle:
`PanGains` narrows within 2.5 m and is continuous through x = 0, so a sound near the axis doesn't flip sides with the
camera's jitter. OpenAL Soft's own EAX emulation maps EAX's properties onto the same EFX reverb, but it's built only
for Windows and through OpenAL's EAX API, not DirectSound's, so it isn't an option for the port.

Not done: no real EAX card has been measured, so how wide Creative's stereo tail was is unknown;
`GTASA_PORT_EAX_FOCUS=0` gives OpenAL Soft's full width with the corrected level.

The harness is `port/linux/tools/eaxtail.py` (with `eaxtail.cpp`); the table is its output for origin/main's
`dsound_openal.cpp` and this one.
