# CAEFrontendAudioEntity::AddAudioEvent as a draft (#120)

a1_1 (Claude Code session)

## Done

- `CAEFrontendAudioEntity::AddAudioEvent` (4dd4a0) from Android's source, a draft under `NONMATCHING`. Its 1600 instructions
  line up with the original's one for one (case order, jump table and all), except for the zero register: the original
  keeps 0 in `ebx` and pushes it, where ours pushes immediates, so it's 0xc2 bytes longer.
- The sound flags (`SOUND_FRONT_END` ...) are local defines in the .cpp, so no header that others include changes.

## Learned

- A local that's always 0 doesn't give cl its zero register: the value is propagated away. Added to the 1657 zero-register
  symptom.

## Next

- Find what on PC holds the zero in `ebx`. Android has no local for it, so it may be something the PC source had that
  Android dropped.
