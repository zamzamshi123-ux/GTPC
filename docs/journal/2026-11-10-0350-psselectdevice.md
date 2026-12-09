# psSelectDevice (#335)

**Done:** `psSelectDevice` (`746190`) matches, reversed from the binary: Android's only returns TRUE. It reads the
subsystems (at most 16) when it isn't being called for a second monitor, shows the adapter dialog (resource 104) when
there's more than one, takes the saved resolution if `GetVideoModeStringArray_` has it, or else the first 800x600x32
exclusive mode, sets the refresh rate and screen size for an exclusive mode and the multisampling level from the menu.
`FrontEndMenuManager`'s offsets 0x54, 0xc8, 0xd4 and 0xd8 are `CurrentOption`, `m_PrefsAntiAliasing`,
`m_PrefsResolution` and `m_PrefsResolutionDisp`.

It has an `rdtsc` in an `__asm` block, which loads `unk_c92104` and `unk_c92108` into `edx` and `eax` before the
`rdtsc` and stores the counter's halves back into them, high first. Nothing else uses them, so they keep their labels.
The window and instance it hands `DialogBoxParamA` are only set on the first call, and cl reads both from one frame
slot on the other path, as nothing defines them there.

Two things it needed: a local for `GetVideoModeStringArray_()`'s result, and a found flag for the search loop (see the
symptom file of the same time).

**Next:** the rest of osw.cpp's drafts, as #335 says.
