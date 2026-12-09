# The audio hardware's constructor, PlaySound and EAX check

## Done

- `CAEAudioHardware::CAEAudioHardware` (4d83e0) and `CAEAudioHardware::PlaySound` (4d86b0) match, from Android's
  source. `sub_4d8490` is a draft, from the asm, as it's PC-only. config/functions.csv lists all three under
  AEAudioEnvironment.cpp (#112), but the aliases already named them as this class's.
- Where the PC differs from Android:
  - The constructor runs 64 channels and doesn't set the frequency scaling factors. It clears `m_nDA8` too.
  - `PlaySound` takes channels up to 64. When `m_nDA8` is set, it calls `UpdateEnvironmentWithSoundType`, with false
    for sounds that have flag 0x200, before `Play`.
  - `sub_4d8490` makes a 3D buffer of 1024 bytes, queries it for `IKsPropertySet` and sets three EAX properties. It
    sets `m_nDA8` to 1 if all three were set, and to 2 if not.
- `CAEAudioChannel::SetFlags` is Android's inline.

## Learned

- `PlaySound`'s offset wants `SoundLengthMs * (StartOffsetMs * 0.01f)`. Android's `/ 100.0f` doesn't become a multiply,
  and without the parentheses cl multiplies the two ints first.
- The clamp to 0 is an `if`, and the environment's flag is a local set to true, then false if the flag is there.

## Left

- `sub_4d8490` stores the third dword of `guid3DAlgorithm` before `dwFlags`, where the original stores it after
  `dwSize`. The other stores are in the original's order.
