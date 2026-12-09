# 2026-11-28: the Ogg Vorbis SDK's vorbisfile.h and vorbisfile.lib in place of ours (sdki)

**Done**
- The user found the original SDKs (2026-11-28). `deps/oggvorbis-win32sdk-1.0.1/` is vorbis.com's win32 SDK 1.0.1 of
  Nov 2003. `deps/eax40/include/eax.h` is Creative's EAX 4.0 header, rev 1.6.3.
- AEVorbisDecoder.h now includes `<vorbis/vorbisfile.h>`. Our hand-written `ov_callbacks`, `OggVorbis_File` (a
  0x2d0-byte pad), `vorbis_info` and seven `ov_*` declarations are gone. The SDK's `OggVorbis_File` is the same 0x2d0
  bytes. `codec.h` includes `<ogg/ogg.h>`, so `build.py`'s INCLUDES gets the SDK's `include` folder, and so do gen-ide's
  two lists (the ide/ files are regenerated).
- Both links take the SDK's `lib/vorbisfile.lib` instead of `config/imports/vorbisfile.def`, which is deleted:
  - `imports.py`'s LIBRARIES has it, and link7.py's `import_libraries` picks it up from there.
  - build.py's `import_libraries` (ld, non-matching) has it.
  - gen-asm.py's `import_symbols` reads it too.
- Its 34 short import entries are the .def's 34 exactly: the same DLL name, hints and name types.
- `eax.def` stays, as there's no eax.lib.
- Tooling:
  - fetch-deps.sh and extract-deps.sh get both downloads (the zip unpacks to `oggvorbis-win32sdk-1.0.1/`; the sha256s
    are SOURCE.txt's, checked against fresh downloads).
  - package-deps.py packs both SDKs' include and lib folders.
  - ide.py's DEPS lists a file of each.
- Docs: docs/third-party.md and docs/decompiling.md's import-table paragraph.

**Learned**
- LINK 7.0 and GNU ld both take the VC6 import library as it is.
  - `imports.py --check` gives 0 differences.
  - `link7.py --compare` is unchanged: .text 0x364a4, .rdata 0x8c3, .data 0x87.
  - `build.py --link-only --link7` is unchanged: 227173 and 225131 bytes differ.
  - data-coverage is unchanged.
- AEVorbisDecoder.h is read by AEStreamThread.cpp and AEUserRadioTrackManager.cpp too. `count-windows --reads` puts no
  count-fragile unit under it, and the build matches.
- eax.h's 22 GUIDs equal the exe's 85eedc-85f03c byte for byte, last defined first. That's #4296's part: its branch
  gets them from eax.h under `<initguid.h>`.
- Don't import gen-asm.py from Python to test one function: it runs `main()` at import, which rewrites asm/.

**Next**
- The deps zip needs re-uploading with the two new folders (maintainer/user).
- Keep looking for Creative's eax.lib.
