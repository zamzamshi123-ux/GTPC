# A rarely run branch keeps an inline a call

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** an inline (`CPlaceable::GetMatrix`) is a call in one arm of an `if` and inlined in its `else`, where the
original inlines both. The logging compiler shows the same cost at both sites but a higher `weighted` in the arm behind
`a && b` (77, over `inlT` 74) than in its `else` (42) or in an arm behind one test (51). `CPhoneInfo::Update` (454340,
#46), for `if (!bPickingUpPhone && (time / 1880) & 1) pEntity->GetMatrix().zz = ...; else pEntity->GetMatrix().zz =
1.0f;`.

**Try:** set a flag under the `&&` and branch on the flag (`b = false; if (x && y) b = true; if (b) ...`), which gave
the same tests and inlined it (#1224, a FAKEMATCH). Android's if/else that sets the flag kept an `and al, 1` the
original doesn't have.
