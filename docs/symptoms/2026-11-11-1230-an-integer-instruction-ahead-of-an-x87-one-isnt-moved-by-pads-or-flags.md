# An integer instruction the original schedules ahead of an x87 one isn't moved by pads, flags or the constant's form

Folded into docs/decompiling.md#the-scheduler on 2026-11-15.

Family: order

**Symptom:** the same instructions, but one integer instruction that the original puts between an `fld` and the `fmul`
by a `__real` constant (or before an `fld`) comes after it here. Seen in four drafts that differ in nothing else:

- `CFileLoader::LoadCarGenerator` (537990): `fld [eax + 0Ch]; xor edx, edx; mov dl, cl; fmul [_radToDeg]`, where cl
  gives `fld; xor edx, edx; fmul; mov dl, cl`.
- `CEntryExit::GenerateAmbientPeds` (43e8b0): `fld [eax + 2Ch]; mov eax, [ecx]; fmul [unk_8595ec]`, where cl has the
  `mov` after the `fmul`.
- `CVehicle::AddReplacementUpgrade` (6d3830): `fld [edi + 40h]; mov eax, [eax + 4]; add eax, 10h; fmul`, where cl has the
  `add` after the `fmul`.
- `FxEmitter_c::CreateParticle` (4a2580): `mov [esi + 34h], al; fld [esp + 5Ch]`, where cl loads first.

**Seen:** nothing moved them.

- 0 to 63 `struct` declarations at the top of the file (GenerateAmbientPeds, and `CMenuManager::DrawWindow`, whose
  `add esp, 8` comes after the `fld` of `Rectangle.bottom` here and before it in the original), and 0 to 63 just ahead of
  the function (GenerateAmbientPeds, LoadCarGenerator): the same bytes at every count.
- `/G3` to `/G7`: `/G6` and `/G7` give the same 4 bytes, the others are further off.
- The product as `* (PI / 180.0f)`, `* RADTODEG`, `RADTODEG *`, the folded literal, `/ (PI / 180.0f)`, in double, or
  through a local: the same. With the factor in a global variable (`extern float`), cl loads the global first and
  multiplies by the member, which is further off.

Separately: compiling each game draft of score 0.85 or more (324 of them, audio left out) with its own
`#ifdef NONMATCHING` taken away, as the matching build would, matched none, so the drafts' header blocks aren't what
holds these back.

**Try:** see docs/symptoms/2026-11-11-1636-parentheses-move-an-integer-instruction-across-an-fmul-by-a-constant.md:
parentheses, or a local loaded before the integer code and multiplied after it, matched three of these.
