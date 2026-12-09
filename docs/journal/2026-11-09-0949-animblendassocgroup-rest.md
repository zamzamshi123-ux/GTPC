# 2026-11-09: AnimBlendAssocGroup.cpp's other functions (#98)

**Done:** the seven functions of `CAnimBlendAssocGroup` from 4ce130 to 4ce6e0 match: `CopyAnimation(uint32)`,
`GetAnimationId`, the destructor and all four `CreateAssociations` overloads (sub_4CE5C0 is the one taking a clump,
sub_4ce6e0 the one taking a clump and a list of names). All from Android's source.

**Learned:** two overloads only match with a statement copied into both branches (FAKEMATCH #1212, symptom file of the
same time). The overload taking anim and model names tests `m_aAssociationArray` before calling `DestroyAssociations`,
which isn't inlined there, while the other three inline it with no extra test: written as
`if (m_aAssociationArray) DestroyAssociations();` it matched at once.

**Left:** the 17 small functions from 4ce800 to 4ce930 (list-node helpers and getters of other classes, such as
`CAnimBlendHierarchy`'s `GetAnimSequence` at 4ce8f0). Nothing refers to them and this file doesn't use them out of line,
so they stay in asm.
