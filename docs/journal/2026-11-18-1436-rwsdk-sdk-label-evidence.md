# 2026-11-18: SDK objects' switch labels as evidence for FAKEMATCH cleanup (rwsdk)

**Done:** compared the `$L` labels of the RW SDK objects with ours for the files with tagged sites. d3d9dxttex.c:
DXT1's three-colour loop is now an inlined helper, defined ahead of DecodeColorBlock, which the SDK object's label
numbers back (every `$L` of the file is the object's, offset by one constant); the copy of the texel pointer tagged
FAKEMATCH #2547 is gone. nodeD3D9SubmitNoLight.c: IM3DPRIMCOUNT's strip and fan are separate cases, as the object's
labels have them.

**Learned:** an inlined callee's switch is numbered by the back end and the caller's own by the front end
(docs/symptoms, this date). Other files: rxD3D9SubmitNode still has eleven fewer label numbers than the object in its
indexed path; _rxD3D9SkinInstance nine fewer after its switch; d3d9convrt.obj's D3D9Image32GetFromD3D9Raster has its
format switch numbered as an inlined copy (ours is its own text); d3d9vertexdeclaration.obj's float cases all take nine
numbers each where ours take five to eight. _rpD3D9GenerateVertexShader's object is a later revision, so its labels
(+6 between the texture coordinate switch's second and third targets) can't be read the same way.

**Next:** the unmatched counts above are leads for the files' other tags: they say how many ifs, casts and loops the
original's text had in each region, not which.
