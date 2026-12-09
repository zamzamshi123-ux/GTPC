# 2026-11-14: colhdr, the bracketed normal decompression goes in (#2213, #2214)

## Done

- `CompressedFloat.h`'s `DecompressNormalFloat` returns `(i / 4096.0f)` and `CColTrianglePlane::GetNormalOffset`
  returns `(m_compressedNormalOffset / 128.0f)`, the header's own bracket style (fmz's lead, #2336). With them
  `CCollision::SphereCastVersusVsPoly` (415cf0, #2213) and `CGlass::CarWindscreenShatters` (71c2b0, #2214) match with
  Android's unbracketed text, and their FAKEMATCH brackets are gone.
- `CCollision::ProcessColModels` (4185c0), 8 bytes off under the new header, matches again: both wheel-offset statements
  bracket their three products, `(r * r) - (y * y) - (x * x)`, and the wheel test is Android's unbracketed one.

## Learned

- The `commute` log gave the target exactly: the B-spheres TestSphereBox copy wants its radius pointer temporary
  ≡ 3 mod 4 (above the x, y, z pointers), and the second disk loop's `[base + index]` wants its plain temporary's
  `(n * 64) & 0xffff` above a dereferenced one's `(n mod 4) * 4000h + 8`. Measuring each candidate's shift (one
  logging compile, ~15 s) beat blind combinations: single product brackets shift by 9-10, not 1 (symptom
  2026-11-14-0010).
- Android's `i` counter alone fixes the z sum (-11) but moves the dereferenced temporaries by -1, which turns the
  disk loop's base/index; fmz's `> 0` put that back (+1) at the price of a `jle`. No need for either now.

## Next

- Helpers: `/home/owner/.cache/gtasa-pc/helpers/colhdr/` (tv.py: variant -> logging compile -> the z sum's
  temporaries, the disk loop's commute and try-func; varm.py/lcvar.py repointed from fmz; v/ variant files).
