# 2026-11-12: d3d9convrt.c's last three converters under VC6 (rw20)

**Done**
- `D3D9ConvR8G8B8A8ToA4R4G4B4` (8009d0), `D3D9ConvR8G8B8A8ToA8R3G3B2` (800a10) and `D3D9ConvR8G8B8A8ToR4G4B4` (800a40)
  match with the pixel built in a local `pixOut` (Android's name for the converted pixel in d3d8tex.cpp) and returned.
  FAKEMATCH #1891. Their cl 13 notes are gone.

**Learned**
- docs/symptoms/2026-11-12-0145-vc6-orders-a-returned-or-chain-its-own-way.md: returned as one expression, VC6 picks
  the ORs' order itself; assigned to a local, or with each byte cast to `RwUInt32`, it follows the source.

**Next**
- d3d9device.c's `D3D9System` (7f5f70), the last file on config/renderware-cl13.txt.
