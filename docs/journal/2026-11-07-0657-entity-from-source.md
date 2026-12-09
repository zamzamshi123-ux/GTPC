# CEntity from source

#4: Entity.cpp's functions, from Android's source, with the list and node functions that PC doesn't inline and CRect::Add.
Those are declared inline but are called out of line, so they're emitted here and accepted from this file.

PC differs from Android in a few ways. GetIsOnScreen also tests the mirror's frustum, CreateRwObject and PreRender update
the night colours (`nvc`, `sub_5d72c0`), the axes in CreateEffects are locals, not statics, and the random seed there is `day + this`.

Six are drafts, all with what differs written next to them: HasPreRenderEffects and DoesNotCollideWithFlyers (a 16-bit flags
test, in symptoms), CreateEffects (where two fadds go), ModifyMatrixForTreeInWind (two registers swapped), PreRender (the original
calls the CVector operators in its later branches, so its inlining ran out somewhere that ours doesn't) and RegisterReference
(where three registers are saved).

Left in asm: the small functions at 43e0e0 to 43e1b0, 446fc0 to 447020, 536c40 to 536dd0 and the ones in Dummy.cpp's list
around 532800. They're inline copies from other units, or functions nothing here reaches, and nothing shows what they belong to yet.
CPlaceable::SetOrientation and SetHeading at 439a80 and 43e0c0 are the same kind of copy.
