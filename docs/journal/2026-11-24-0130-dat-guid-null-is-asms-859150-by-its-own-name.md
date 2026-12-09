# 2026-11-24: dat, GUID_NULL is asm/'s 859150 by its own name, so LINK doesn't pull Uuid.lib's cguid_i.obj (#3736)

**Done:** asm/rdata/00859150_unk_859150.asm defines `_GUID_NULL` (public, at unk_859150), and the three
config/aliases rows that joined it to unk_859150 (AEAudioHardwarePC.cpp, AEStaticChannel_PC.cpp,
AEStreamingChannel.cpp) go. No byte of the build changes.

**Why:** a weak external only applies when no library defines the name, and Uuid.lib's cguid_i.obj does, so LINK
pulled it for the three audio files' GUID_NULL: its 170 GUIDs (0xaa0 bytes) came between strmiids.lib's and Uuid.lib's
objidl_i.obj at 88766c, and the original has none of them. LINK searches a library only for a name no object
defines, so the original's GUID_NULL was an object's (the 16 zeros at 859150, ahead of conversations.cpp's dsound.h
GUIDs; which header defines it there is still unknown, docs/data-left.md). Defining the name in asm/'s object says
that much. `link7.py --emulate-order --compare` on main (2026-11-24, with #3995, #3998 and #4003) shows the +0xaa0 shift at 88766c gone; with #4005 too, `.rdata` has no drift left from 875370 (an alignment phase) to 88df44 (asm/'s zeros).

**Gates:** all passed (build.py `matches`, original 23343eaae1b8ec10, patched equal, try-func --all 0 failed, --nonmatching --link-only built, check-relocation 0 unexplained, link7.py --nonmatching --check exit 0, gen-ide.py --check, check-build-tools.py 0 problems).
