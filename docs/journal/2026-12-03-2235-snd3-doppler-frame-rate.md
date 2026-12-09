# 2026-12-03: peds' voices outdoors: not EAX, the Doppler shift at high frame rates (#4923, snd3)

After #4928 the user still heard peds' voices sound wrong when walking among them outdoors, frame limiter off. EAX
was the suspect, since the earlier A/B had pointed at it.

**What EAX does outdoors: nothing.** PC's EAX calls are FXSlot0's environment and Room (`SetReverbAndDepth`, from
`CAEAudioEnvironment::GetReverbEnvironmentAndDepth`) and each sound's source Room at `PlaySound` (0, or -10000 for
unpausable front-end sounds). There is no obstruction, occlusion or direct filter in PC's code. On the main map with no
audio zone active the environment is `AE_ENVIRONMENT_NOREVERB`, depth -100, so the Room is -10000 mB and the reverb is
silent. A scratch hook (never committed) traced every DirectSound and EAX call of a run, frame by frame, with the
camera's position and forward: CJ walking a loop at Grove Street and at Santa Maria beach, at noon with ped density 3,
the camera turned by a mouse moving with real time, both on llvmpipe (35 fps) and with the null renderer uncapped
(160 fps). Every run had Room -10000 and no zone for the whole walk. The traced calls replayed through
`dsound_openal.cpp` on the wave writer with EAX on and off differ no more than two EAX-off replays do (5 ms blocks:
level difference median 0.17 against 0.24 dB, balance 0.03 against 0.07 dB). `eaxtail.py` with Room -10000 gives
identical output on and off, with a silent tail.

**What jumps from frame to frame: the frequency.** With the frame limiter off, `SetFrequency` on a speech line went
12228, 13377, 12000, 12197, 13143, 12000 Hz on consecutive frames, a pitch jump of up to 1.9 semitones each way.
`CAESound::GetRelativePlaybackFrequencyWithDoppler` takes the speed as the change in distance from the camera
between the last two frames, divided by the change in `CTimer::m_snTimeInMilliseconds` between them. That clock adds
each frame's whole milliseconds. At PC's limiter that's 33-40 ms. Uncapped, frames 0-2 ms apart (the headless run's
frames came 3 to a 14 ms tick) carry the sound's and the camera's movement over the frame's fractional time step. The
speed then comes out up to twice too high, often past the 35 m/s clamp, or as no Doppler at all when two frames share
a millisecond (`GetDopplerRelativeFrequency` returns 1). This is PC's own code, so PC does the same with the limiter
off. The fix is under GTA_FIXES (docs/decompiling.md), as #4799's rain and #4850's doors were:
`CAESound::SetPosition` times the positions by the frames' time steps added up, and keeps the reference at least
40 ms (1/25 s) old. A frame that long makes the last frame the reference, as PC does. A shorter one moves the
reference along the line to the last frame, to 40 ms ago. At 25 fps nothing changes.

Uncapped (~160 fps) Grove Street walk, 100 s each, PC's code against the fix (frequency steps between consecutive
`SetFrequency` calls of audible sounds, in cents; "flaps" are steps over 20 cents that reverse the step before):

| case | speech: median / p90 / p99 | speech flaps | all sounds: median / p90 | all flaps |
|---|---|---|---|---|
| looking round, PC | 18.4 / 82.4 / 203.8 | 29.9% | 6.3 / 51.0 | 16.5% |
| looking round, fix | 0.6 / 3.6 / 18.4 | 0% | 0.7 / 5.7 | 0.1% |
| camera behind, PC | 3.6 / 5.1 / 6.2 | 0% | 3.9 / 27.8 | 8.1% |
| camera behind, fix | 0.1 / 0.3 / 0.9 | 0% | 0.1 / 0.6 | 0% |
| llvmpipe 35 fps, PC | 0.4 / 0.9 / 1.7 | 0% | 0.6 / 2.0 | 0.1% |

On the wave writer, a 300 Hz tone driven by a speech line's traced calls (pitch per 10 ms block from zero crossings):
PC's run has 10 ms steps p90 32.7 cents, 35 blocks over 20 cents in 1.8 s; the fix's p90 is 3.0 cents, with 1 block.

The camera: the traces have no back-and-forth camera steps (0 to 3 in 2800-17700 frames, steps over 2 cm reversing the
one before) and no yaw reversals, and the speech positions move smoothly frame to frame. The pan jumps found were all
a channel taken by a new sound. The camera flicker the user sees on a GPU wasn't in these headless runs (cam1's
issue).
