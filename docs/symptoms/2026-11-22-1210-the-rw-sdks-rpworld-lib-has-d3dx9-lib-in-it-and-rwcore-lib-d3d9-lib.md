# The RW 3.6 SDK's rpworld.lib has DirectX 9.0b's d3dx9.lib in it, and rwcore.lib its d3d9.lib

Family: tools

**Symptom:** the original's code from 748f20 is RenderWare's world objects, then D3DX's 60 members, then RenderWare
again, which looks like two RenderWare libraries with d3dx9.lib between them on the command line. And the
`Direct3DCreate9` delay-load thunk (807c10) is in the middle of RenderWare's core objects (after `babinfrm`, before
`bapipe`), where no import library on the command line would put it.

**Try:** the SDK's libraries (deps/rw36, reference only) say how RenderWare was packaged. rpworld.lib's 227 members
are DirectX 9.0b's d3dx9.lib's 205, byte for byte, then the 22 world objects; rwcore.lib's first 7 members are
d3d9.lib's 7 import objects, byte for byte; rtpng.lib has libpng's and zlib's objects after rtpng.obj. Each of
src/RenderWare's files has exactly one SDK library with a member of its name (`stdkey.obj` is rphanim's and
rpuvanim's, by folder), and so do every libpng and zlib member the exe has, so config/archives.csv takes the SDK's
split and member order (#3752). The SDK's members are listed in the reverse of their build's command line, and
LIB.EXE 7.0 does the same: it writes a library's members first (reversed) and then the objects, last first, so
tools/archives.py gives LIB the objects in reverse to get the SDK's order. The pull order then has the original's
sequence of libraries: rpanisot, rpworld (with D3DX), rphanim, rpskin, rpuvanim, rtanim, rtbmp, rtdict, rtpng (with
libpng and zlib interleaved as the original's), rtquat, rtslerp, rwcore (with the d3d9 thunk among its members),
rpmatfx.
