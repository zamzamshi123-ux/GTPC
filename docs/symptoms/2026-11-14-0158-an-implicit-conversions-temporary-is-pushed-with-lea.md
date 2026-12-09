# An implicit conversion's temporary is pushed with `lea`; `T(args)` pushes the constructor's eax

Folded into docs/decompiling.md#constants-and-data on 2026-11-14.

Family: classes

**Symptom:** a call takes a class temporary by `const &` (`pObj->SetMatrix(CMatrix(&m, false))`), and the original
pushes the temporary's address again after the constructor (`call ??0CMatrix; lea edx, [esp + 0bch]; push edx`) where cl
pushes the constructor's return (`push eax`), and the destructor still runs right after the call, so it isn't a named
local. Two such cases' tails then fail to cross-jump (their argument registers differ), which moves which copy every
later `return 0` merges into. `CRunningScript::ProcessCommands1900To1999` (46b460), 1988 and 1990.

**Try:** an implicit conversion: give the constructor's last parameter a default (`CMatrix(RwMatrix *, bool = false)`)
and pass the pointer itself (`pObj->SetMatrix(&temp_matrix);`). cl pushes an implicit conversion's temporary with `lea`
and keeps each one in its own slot, as the original does. Explicit forms all push eax (a cast to `const T &`, a base
class, a virtual destructor, `explicit`, a constructor defined in the same file, a non-const reference parameter); a
named local in a block gives `lea` but shares one slot between sibling blocks. 46b460 went from 3921 bytes and 0x60 too
long to the original's size; CCutsceneObject::ProcessControl matches written `*m_pMat = RwFrameGetLTM(m_pFrame);` the
same way, without the block its named local needed.

**Also (implt, 2026-11-14):** a one-argument functional cast `CMatrix(m)` and a C-style `(CMatrix)m` are explicit too
and push the constructor's eax (`IsOnScreen`, 6e67a0); only the bare pointer converts with `lea`. The same form
replaced six named-matrix blocks that had been written for the `lea` in matched functions, each as Android's assignment
without the `CMatrix(..., false)`: `*m_pMat = RwFrameGetLTM(m_pFrame);` (CCutsceneObject::ProcessControl and PreRender,
CHandObject::ProcessControl and PreRender), `MatLTM = RwFrameGetLTM(...);` (CSpecialFX::AddWeaponStreak, three) and
`vecResult = camMatrix * In;` (IsOnScreen, through `operator*(const CMatrix &, const CVector &)`). A scan of the cl 13
game drafts for a constructor call followed by `push eax` on one side and `lea r, [esp+N]; push r` on the other found no
others once 46b460 had it.
