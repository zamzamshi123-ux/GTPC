# Steam tells a plain getter from an address-first pointer

Family: locals

**Symptom:** a draft gets its cl 13 colouring from an invented pointer form of an inline getter, written as
`CVector *p = &m_pMat->GetTranslate(); if (!m_pMat) p = &m_transform.GetTranslate();`, in place of the plain
`GetPosition()`. cl 13 compiles both to the same `lea; test; jne; lea` select, and they differ only in the pointer's
priority. So the compact exe's instructions can't say which one the source had.

**Try:** compile both with VC10 and compare them with the Steam exe, stack offsets masked. In
`CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0, Steam 677940, `certain`), fMinHeight's `pVehicle->GetPosition().z`
gives Steam's water block exactly: `test edi, edi; je; add edi, 30h; jmp; lea edi, [esi + 4]`, with the matrix register
reused. The pointer form gives `lea eax, [edi + 30h]; test edi, edi; jne; lea eax, [esi + 4]`, 13 lines off. Some
spellings compile to the same VC10 bytes, so Steam can't choose between them. Here those were a `const CVector &` used
once, `CPlaceable::GetPosition()`, split declarations and brackets that don't change the sum's tree. cl 13 can still
tell some of them apart: every bracket in that sum changed its x87 code, even one around the whole right-hand side.
