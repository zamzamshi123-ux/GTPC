# 2026-11-24: fin, fluff.cpp's twelve unread bytes (#3736)

**Job:** the 8 `.bss` bytes at c6e980 that LINK 7.0 left out (lnk8,
[2026-11-24-0310](2026-11-24-0310-lnk8-link7-matching-mode-and-libcmts-two-bytes.md)): fluff.cpp's
`fluffUnreferencedWord` came out at c6e980 under `link7.py --emulate-order --emulate-copies --compare`, 8 early. The
maintainer's rule now is right bytes and readable code, so an unread definition with a name per the naming rule will do.

**Done:**
- fluff.cpp's placeholder is `int32 fluffUnreferencedWords[3]`, c6e980-c6e98b. Nothing in the original refers to any of
  it. Its config/data row starts at c6e980 (11560 bytes), credits.cpp's room is 8, fluff.csv's 15 labels on the row are
  rebased (+8), and config/link.txt loses `bss/00c6e988_unk_c6e988.asm`, an entry for a file long gone that no row
  covers now.
- fluff.cpp's drift point is gone. The others are MD5Init +0, asm/'s event.cpp data at c8cdbc -4, `trapDisplay`
  +0x18, `d3dxtok_vs` +0x10 (an alignment there takes up 8 of it) and `__rxD3D9VertexShaderConstants` +0.
  `.bss` objects laid out as the original's: 240 of 240.

**Learned:**
- credits.cpp can't hold the bytes. Defined first, last or between, an unread array comes ahead of
  `CCredits::bCreditsGoing` in credits.obj's `.bss` under the precompiled header, and the original has
  `bCreditsGoing` at c6e97c, right after `CreditsStartTime`. build.py's link doesn't show it, as config/aliases sends
  the name to its label; LINK's `data-layout.txt` does (bCreditsGoing +8).
- config/link.txt keeps an entry for every asm/ file there ever was, and build.py takes one out of the link when a
  row is at its address. An entry for an address no row covers any more, with no file, stops the build.

**Gates:** see the pull request.
