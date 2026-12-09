# 2026-11-07: AEMP3BankLoader.cpp

**Done:** all 16 functions of #123 and their two unwind funclets, with `sub_4dfb60` from #121.

**Learned:** PC's `CAEMP3BankLoader` is Android's name only: there's no virtual function, no ZIP file or thread, and it shares
`CAEBankLoader`'s members, loading through the request queue at `field_24` as the base does. `CAETrackLoader` is Android's
`CAEMP3TrackLoader` with a path to the disc (`getDvdGamePath`) instead of ZIP files, and `sub_4e0a70` reads a track's header, the
first 0x1F84 bytes of its data, which `GetDataStream` then starts after. The three findings are in `docs/symptoms/`.

**Decided:** `CAEBankLoader::Initialise` and `sub_4dfb60` went in `AEBankLoader.cpp`, not in the chunk's file, as `Initialise` only
matches with `sub_4dfb60` compiled earlier in its file. `AEDataStream.h` gets the constructor and padding up to the real 0x28
bytes, which #603 replaces with the real members. `CAETrackLoader::Initialise` has a FAKEMATCH, #629.

**Next:** `AEGlobalWeaponAudioEntity.cpp`'s other functions are still free in #121.
