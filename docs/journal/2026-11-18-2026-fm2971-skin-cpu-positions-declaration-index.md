# 2026-11-18: fm-2971, _rpD3D9SkinAtomicCreateVertexBuffer's CPU-skinned positions (#2971, part)

**Done.** One of the three invented parts in 7c9680's CPU-skinned branch is gone. The positions now fill
`declaration[declarationIndex]` from `declarationIndex = 0;` and increment it ahead of their two stream stores,
the order every other CPU-skinned block has (normals, prelight, texture coordinates). That gives the same code as
`declarationIndex = 1;` ahead of the stores, so the `declarationIndex = 1;` tag is gone and the normals' increment
order is no longer a one-off. Still tagged: `stream = 0;` in the normals and the accesses through
`vertexStream[stream]`.

Variants (try-func --diff against 7c9680, scored as differing instructions after masking esp offsets and call
targets; "match" is byte-identical):

| form | result |
|---|---|
| positions `declaration[0]` + `declarationIndex = 1;` after the stores, normals through `[0]`, ++ last | 90 |
| positions through declarationIndex from 0, ++ after the stores; normals through `[0]`, ++ last / ++ first | 90 / 90 |
| positions through declarationIndex from 0, ++ after the stores; normals as tagged | 3 |
| **positions through declarationIndex from 0, ++ ahead of the stores; normals as tagged** | **match** |
| `stream = 0;` at the positions, positions and normals through `[stream]` | 89 |
| `stream = 0;` at the positions, positions through `[0]`, normals through `[stream]` | match (moves the tag only) |
| normals' `stream = declaration[0].Stream;` | 5 |
| normals' `stream = (usageFlags & rpD3D9GEOMETRYUSAGE_DYNAMICNORMALS) ? 0 : 0;` | match (not natural) |
| normals through `[0]`, ++ first | 89 |
| positions through `vertexStream->`, normals through `[0]` / positions `[0]`, normals `->` | 89 / 89 |
| normals through `resEntryHeader->vertexStream[0]` | 197 |

- The identical-arms `?:` matching fits symptom 2026-11-17-0230: VC6 forwards a plain `stream = 0` copy into
  every read, but not the merged value of a `?:`. So the SDK's normals read the stride through something VC6 hasn't
  settled to stream 0 when it forwards the positions' stored 12. Any form that VC6 settles to `[0]` early folds the
  12 (89-90 off, a cascade through the whole function's registers). A plain `stream = 0` behaves this way only when
  the positions don't use it.
- In the exe the 12 and the 4 are constants held in registers (`mov eax, 0Ch`, `mov ecx, 4`) and reused for the
  positions' store, the normals' `add [ebp+8], eax`, `or word ptr [ebp+0ch], cx`, the Offset (`mov si, ax`) and
  the prelight's `add edx, ecx`.

**Next:** a natural source for a stream value that VC6 doesn't settle to 0 before forwarding would close #2971. The
GPU branch's `? 0 : numStreams - 1` changes the code, since the exe's CPU normals have no test.
