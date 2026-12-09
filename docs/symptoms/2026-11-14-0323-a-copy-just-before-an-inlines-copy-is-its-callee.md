# An unexplained copy right before an inline's copy can be the inline it calls

Folded into docs/decompiling.md#inline-copies-and-function-order on 2026-11-14.

Family: calls

**Symptom:** a small still-asm copy with no references sits right before a matched copy of an inline from the same
header. 50e400 (`mov eax, [esp+4]`, then stores 0, 0, 1.0f to the result, `ret 4`) is a `thiscall` that returns a
`CVector(0, 0, 1)` and never reads `this`. It comes right before 50e420, Camera.cpp's copy of `CPlaceable::GetUp`, whose
fallback is the same vector. Our `CPlaceable::GetUp` wrote `return CVector(0.0f, 0.0f, 1.0f);` itself.

**Try:** have the outer inline call the inner one, as Android's header does. Android's `CSimpleTransform` has
`CVector GetUp() const { return CVector(0.0f, 0.0f, 1.0f); }` and its `CPlaceable::GetUp` returns
`m_transform.GetUp()`. With both, Camera.obj emits `?GetUp@CSimpleTransform@@QBE?AVCVector@@XZ`, it matches 50e400, and
`CPlaceable::GetUp`'s copy and every caller that inlines it stay the same. Placeable.h is in nearly every file, though, and
the new declaration flips ProcessArrestCamOne's pad (#2205).
