# 2026-12-01: a user track at another sample rate goes silent: the stream switch's fade stops it (lx29, #4696)

**Done:**

- **Confirmed in PC's code.** `CAEStreamingChannel::Service` (4f2550), `Stop(bool)` (4f1a90) and `Play` (4f1d40) are
  `matching`, so the source is PC's logic. When `FillBuffer` meets a next track at another rate, it fills the rest
  with silence (`m_bSilenced`). Two slot changes later `Service` switches tracks: it sets the status to PAUSED, calls
  `Stop(false)`, then `PrepareStream(next, 0, false)` and `Play`. `Stop(false)` asks `AESmoothFadeThread` for a 35 ms
  fade to silence that stops the buffer at its end. `Play` cancels a fade only when the status is
  STREAM_STATUS_STOPPING, and here it is PAUSED. So the fade thread goes on fading and calls `Stop()` on the buffer
  about 35 ms after `Play` has started the next track. The stream stays on that track with the buffer stopped.
  Nothing restarts it except a change of frequency scale. PC has the same fade thread and the same order, so PC has
  this bug too. It isn't a timing accident: the fade always ends after `Play`.
- **Fix** (`GTA_FIXES`, original in the `#else`): in the switch, the fade on the buffer is cancelled and the buffer is
  stopped at once, as `Play` and `SetReady` do for a stopping buffer. The buffer only holds the silence `FillBuffer`
  wrote, so there's nothing to fade. Listed in docs/decompiling.md's fixes table.

**Verified** (the Linux port's headless build with OpenAL and FFmpeg, from PR #4699's branch, with `GTA_FIXES`;
every run in bwrap with its own `/dev`, an empty `/run/udev`, a private `/tmp`, `--unshare-net`; sound to OpenAL
Soft's wave writer under the scratchpad, read per second with a Goertzel filter on the test tones; uncommitted debug
switches: lx27's, which scans the user tracks and opens Audio Setup on the MP3 player, and one that puts CJ in an
Infernus tuned to the MP3 player, with the scripts stopped so the intro cutscene doesn't stop the radio):

- Tracks: `a_440_44k.ogg`, `b_660_22k.ogg` (PC's Vorbis decoder), `c_880_48k.wav`, `d_550_44k.wav`,
  `e_330_22k.wav` (PC's WAV decoder), 9 s each.
- Before the fix: sequential mode, 22050 → 48000 Hz: the 880 Hz track never sounds, and the play time hovers at
  2-3 s for the rest of the run.
- With it, from Audio Setup: 3 sequential runs (22050 → 48000 → 44100 → 22050 → 44100 each) and 3 random-mode runs
  (3 to 5 rate changes each). From the car: 4 sequential runs with 6 rate changes each. All 48 rate changes played the
  next track, at the right tone, for its full length.
- PC's design still leaves a gap at a rate change: the rest of the slot, then one slot of silence (about 2-4 s at
  44100 Hz, up to 9 s at 22050 Hz). Tracks at the same rate run on with no gap. Both are PC's behaviour and weren't
  touched.
- Gates (matching builds unchanged; `build.py --nonmatching --fixes` builds): in the PR.

**Learned:**

- The smooth fade thread acts later, on its own thread. A `RequestFade(..., true)` followed by a `Play` in the same
  call needs a `CancelFade` in between. PC's `Play` only does that for STREAM_STATUS_STOPPING.
