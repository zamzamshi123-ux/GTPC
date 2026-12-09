# 2026-11-28: the EAX GUIDs in AEAudioChannel.cpp, and asm/'s last data files under LINK 7.0 (adt)

**Done**
- asm/rdata/0085eedc went, with the same bytes: the EAX 4.0 SDK's 22 GUIDs (85eedc-85f03c) are written out with
  `DEFINE_GUID` in AEAudioChannel.cpp, after its includes and `<initguid.h>`, in the header's order (CLSID_EAXDirectSound
  first, cl writes them last defined first). It's the route GUID_NULL took in conversations.cpp (#4224, merged): there's no
  EAX SDK under deps/ and Android has no EAX. The names are the SDK's (each "real name unknown", with the old labels:
  `EAX_GUIDS` is EAXPROPERTYID_EAX40_Context). AEAudioHardwarePC.cpp reads two of them as `extern "C"`, as eax.h
  declares them, and the alias rows follow the C names. data-rows.py placed the 22 sections (config/data, config/labels).
- tools/library-data.py's asm_data skips a data folder that's gone (asm/bss went in #4224), which data-rows.py needs.
- Every other data file left was checked under `build.py --link-only --link7`, against the compact exe at the same
  addresses: docs/data-left.md's adt table.

**Learned**
- data-coverage.py: 0x5e3 to 0x483 bytes (`.rdata` 7 files 0x5af to 6 files 0x44f). Neither audio unit is count-fragile
  (count-windows `--only Audio/AE` unchanged).
- LINK 7.0 writes 858378, 884c39, 8a1fa4 and 8a5a4c's bytes itself (0 differ). 858380 and 88df44 are its /DEBUG
  directory and CodeView record, which postlink.py zeroes (12 and 101 bytes differ before the pass, 0 after). The IAT
  (asm/imports) is the dump's loader values. LINK writes its own IAT and iat.py writes asm/'s values over it (852 of 888
  bytes differ before the pass, 0 after).
- Two of those files are still read by postlink.py's passes under LINK: asm/imports (iat.py) and 008a1fa4 (delay_names'
  two pad bytes). They're the dump's and the linker buffer's, not an input's.

**Next**
- At the flip, the six linker files can leave asm/ and config/link.txt with ld. If asm/ is to have no data at all,
  iat.py's and delay_names' bytes would have to move to config/. That's the maintainer's call.
- HASP4's `_TEXT_HA` (c9e000) stays with HASP4's asm.
