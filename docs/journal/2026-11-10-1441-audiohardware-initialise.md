# CAEAudioHardware::Initialise matches

From Android's `Initialise` (#113), with DirectSound in OpenAL's place: `EAXDirectSoundCreate8`, `GetCaps` into a `DSCAPS`
at 0xdac, `SetCooperativeLevel` on the window, the primary buffer's format (`sub_4d9640`, a placeholder) and
`GetSpeakerConfig` into 0xda4. The channel count comes from the caps' free 3D buffers (`dwFreeHw3DAllBuffers`): 24 or
more give up to 64, 7 of them for smooth fades, and fewer give 48 software channels. If the menu's
`m_PrefsAutoMediaScan` is on it starts the user track scan and polls its result, as `CMenuManager`'s scan screen does.

What it took:
- The bank loader's `new` is 0x6e4 bytes, so `field_66c` is 60 slots. Its constructor (4dfb10, labelled
  `dummy_4DFB10`) is declared on `CAEMP3BankLoader`: with only an implicit constructor `cl` didn't use the call's result
  as the pointer.
- One `HRESULT hr` for both failure tests (the symptom file of this time).
- The labels `_startUtraxThread` and `InitializeUtrax` have no class in them, so the name check refused them. They were
  renamed across `asm/` and Frontend.cpp's alias rows to the Itanium names under the class placeholder the source already
  uses, `_ZN16CUserTracksStuff16startUtraxThreadEv` and `_ZN16CUserTracksStuff15InitializeUtraxEv`, as was done for
  `MaxNumberOfPedsInUse`. The build still matched.

`sub_4d9640`, the last function of the unit, matched too: it creates the primary buffer (`DSBCAPS_PRIMARYBUFFER |
DSBCAPS_CTRL3D`), sets its PCM format, takes the 3D listener from it into `field_E0C` (at the origin, facing +y with -z
up, no rolloff or Doppler, deferred and then committed), releases it and calls AEAudioEnvironment.cpp's `sub_4d8490`. Its
bit depth is a 32-bit argument: the original reads it whole and only the `WAVEFORMATEX` field is 16 bits, so the block
align is `format.wBitsPerSample / 8 * nChannels`. It leaks the buffer when `SetFormat` fails, as the original does.
