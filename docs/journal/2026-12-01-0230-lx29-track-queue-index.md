# 2026-12-01: the MP3 player's start stall is the radio's track queue losing its next track (lx29, #4697)

**Done:**

- **Root cause.** Traced with uncommitted logging in the radio manager, the stream thread and the streaming
  channel. The stall isn't a stale READY in `RADIO_WAITING_TO_PLAY`: the radio starts the first track correctly.
  It happens one frame later, in `RADIO_PLAYING`:
  1. The MP3 player starts at a random offset (0-300 s, modulo the track's length). When that is within one stream
     buffer (0xc0000 bytes, about 4.5 s at 44100 Hz) of the end, `PrepareStream`'s first fill already concatenates
     the next track, so the channel's active track becomes `TrackIDs[1]`.
  2. In the first `RADIO_PLAYING` frame, `CheckForTrackConcatenation` (4ea930, `matching`) runs both its blocks.
     The play mode block fires because the mode changed to or from sequential (`m_lastRadioMode`). It queues the next
     user track at `TrackIndex` 1, which leaves `TrackIndex` at 2. The concatenation block fires because the active
     track is `TrackIDs[1]`. It shifts the queue, finds `TrackIDs[1]` empty, and queues at `TrackIndex`, which is
     still 2. So `TrackIDs[1]` stays -1 and the `PlayTrack` that follows has no next track (lx27's odd queue,
     `2, -1, 3` with types USER and OUTRO, was this).
  3. `CAEStreamThread::Service` only keeps the playing stream (`SetReady`) for a request that has a next track. With
     -1 it prepares the track again from its start (`PrepareStream(..., true)`): the buffer stops, then STOPPED,
     then READY.
  4. The radio, in `RADIO_PLAYING`, acts on STOPPED (it moves to the next track) but has no case for READY. If its
     frame reads the status while `PrepareStream` is filling, it sees STOPPED and goes on with an audible restart.
     Otherwise it sees READY and stays silent for good. That matches lx27's "about half": with 9 s test tracks, the
     start lands near the end about half the time, and then the READY/STOPPED race decides.

  PC runs the same code, so the stall is PC's. On PC it needs the play mode to have changed since the radio last
  played (as when it's changed in Audio Setup and then the MP3 player is picked), and a start within 4.5 s of a
  track's end. With real songs that's a few percent of starts. lx27's debug switch sets the play mode directly, so
  every start had the first condition.
- **Fix** (`GTA_FIXES`, original in the `#else`): the concatenation block queues from `TrackIndex` 1 again. The
  request then carries a next track, and the stream thread keeps the playing stream. Listed in docs/decompiling.md's
  fixes table.
- **Found on the way, #4702** (a separate PR): PC's WAV decoder seeks to a whole sample, not a whole stereo frame.
  After such a seek, a concatenation inside `PrepareStream` comes back 2 bytes short and is taken for the stream's end,
  so the next track stops after one slot. It made some runs with this fix look like a second prepare. Those runs
  weren't stalls.

**Verified** (the Linux port's headless build from PR #4699's branch, with `GTA_FIXES`; every run in bwrap with its
own `/dev`, an empty `/run/udev`, a private `/tmp`, `--unshare-net`; sound to OpenAL Soft's wave writer; two 9 s
tracks, `a_440_44k.ogg` and `d_550_44k.wav`, sequential mode; an uncommitted debug toggle for the fix in one binary):

- From Audio Setup (lx27's switch). Without the fix: 13 of 24 runs sent the request with no next track; 6 stalled
  with READY and 7 restarted the track. With it: 0 of 54 (6 + 24 + 24) runs did either, and the player went on to the
  next track each time.
- From a vehicle (uncommitted switch: an Infernus spawned as the cheat does, CJ put in as driver, its radio on
  `RS_MP3`, scripts stopped so the intro cutscene doesn't stop the radio; the random state moved on 1-12 times for
  different offsets). Without the fix: 2 of 11 radio starts had both blocks in one frame, and both stalled. With it:
  4 of 11 had both blocks, and none stalled or sent a request with no next track.
- Gates (matching builds unchanged; `build.py --nonmatching --fixes` builds): in the PR.

**Learned:**

- `CAEStreamThread::Service` re-prepares whenever a request has no next track. Any `PlayTrack(..., -1)` while the
  radio plays restarts the track, and the radio stalls if it reads READY.
- `PrepareStream` sets STOPPED before its fill and READY after it, so another thread can read either. The fill
  decodes 4.5 s of audio, which makes the window wide.
