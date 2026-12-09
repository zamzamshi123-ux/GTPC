# 2026-12-01: the save-load hang in the headless x86-64 build is a race in the bank loader (mx6, #4677)

**Done:**

- **Reproduced.** I loaded mx3's post-play save (the "Ryder" save after #4668's tour) from the menu with mx3's
  uncommitted load hook. The headless x86-64 build hung in 4 of 14 loads. An uncommitted check after 2 million
  `InitialisePostLoading` turns printed which of the 12 banks were missing. Each time it was the weapons bank
  (`SND_BANK_GENRL_WEAPONS`) in `SND_BANK_SLOT_WEAPON_GEN` (5). The first 6 runs I did, and mx3's own binary run again,
  all loaded, so the hang is intermittent; mx3's two hangs were bad luck.
- **Root cause.** Requests and completions were traced (uncommitted, `GTASA_DEBUG_BANKS`). At start-up,
  `CAudioEngine::Initialise` asks for the loading tune's two halves as single sounds in slots 2 and 5 (requests 3 and
  4). The load then asks for the weapons bank in slot 5 (request 13). Every request in `readAudioStreams` waits on the
  same CD stream channel (4), and each one calls `CdStreamGetStatus` itself, in slot order. The tune's half sits in
  state 3 once its sound read is queued. Then a read ends between request 4's status check and request 13's, so
  request 13 goes ahead and later finishes first. The hung runs show `done 13 bank 143 slot 5` and then
  `done 4 bank 82 slot 5 sound 7`. The tune's half overwrites the slot's `Bank`, nothing asks for the weapons bank
  again, and the wait loop spins for good. PC's loader is the same code, so PC has this race too. The headless
  build makes it likely because it calls `Service` in a tight loop while the reader thread is busy. Nothing about it
  is 64-bit.
- **Fix** (`GTA_PORT` arms in `AEPCBankLoader.cpp`; the `#else` keeps the original text): `readAudioStreams` reads
  the channel's status once per pass and marks it busy after it starts a read. It also serves the requests oldest
  first, starting from the next free entry (`field_668`) and going round the ring. A request whose data is in is now
  always finished before a newer one can start, so a slot's requests finish in the order they were made. The order
  by age also covers the ring's wrap, where a newer request sits at a lower index.

**Verified** (every run in bwrap with its own `/dev`, an empty `/run/udev`, a private `/tmp`, `--unshare-net`;
`ALSOFT_DRIVERS=null`; scratch user folders): with the fix, 24 of 24 headless x86-64 loads of the same save reached
state 9 and exited 0, in three batches of 8 at once. Before it, 4 of 14 hung. The gates are in the PR.

**Learned:**

- Polling one shared resource's status separately for each request is a race when the requests touch the same state.
  Read the status once per pass instead.
- #4676 (the windowed arm64 build's splash crash under qemu) isn't arm64-specific either. `m_currDisplayedSplash`
  reaches 7, past the 7 splashes, when a load takes longer than about 35 s. The notes and an untested fix are on the
  issue; it was dropped for now so the Linux port comes first.
