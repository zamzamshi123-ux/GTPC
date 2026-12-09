# 2026-12-02: six names LINK joined by weak externals now asked for as they're defined (lk3, #4819)

Part of #3736 (lk2's inventory, item 7). `link7.py --matching` joined 9 names by weak externals; 6 were callers'
declarations that differ from the definitions (the other 3 are HASP4's, #4820). Each caller now asks for the name its
definition has, as the original's objects did:

- **AddMessage**: phones.cpp asked for a `GxtChar *` overload nothing defines. PC's text is `char *` (messages.cpp's
  AddMessage, 69f0b0), so `CPhone::apMessages` and `SetPhoneMessage_Repeatedly`/`_JustOnce` take `char *`
  (config/matched's two rows renamed; nothing calls them). The overload's declaration stays in messages.h: removing it
  costs CCam::Process_DW_HeliChaseCam (51a740) 4 bytes (no room downward), so it's tagged `FAKEMATCH (#4831)` as an
  invented count payment.
- **CAEMP3BankLoader's constructor and destructor**: AEAudioHardwarePC.cpp news and deletes a CAEMP3BankLoader, whose
  4dfb10/4dfb20 were defined as CAEBankLoader's. They're CAEMP3BankLoader's now, as AEMP3BankLoader.h already said
  (Android has CAEBankLoader's too, but PC's base has none of its own); config/matched's rows renamed.
- **CAEWMADecoder**: AEUserRadioTrackManager.cpp declared the Windows Media decoder again as CAudioFileWindowsMedia.
  The class moves into AEWMADecoder.h (with the Linux port's members under `PLATFORM_LINUX`), and the track manager
  and the port's FFmpeg decoder (port/linux/audio/usertracks_ffmpeg.cpp) use it.
- **GetWantedLevel**: Crime.cpp and TaskAttack.cpp called a `CPed::GetWantedLevel` nothing defines; Android's text
  calls `((CPlayerPed *)...)->GetWantedLevel()`, whose copy 41be60 is. Ped.h's declaration stays (`FAKEMATCH (#4831)`):
  removing it keeps every byte but takes Stats.cpp's 55a780 window from -2..+0 to -1..+1.
- **AnisoAvailable**: osw.cpp declared it `extern "C" bool8 anisotropySupported`; it's TxdLoad.cpp's
  `bool AnisoAvailable`.

**Measured:** build.py matches; `link7.py --matching` joins 3 names (HASP4's) instead of 9, and its compact and normal
exes are the same bytes as before (f266d2df..., 1f6afc80...). count-windows.py --check passes (51a740 now -1..+2).
The Linux port's touched units compile.
