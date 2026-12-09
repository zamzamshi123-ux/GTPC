# A template Clone that calls a setter waits for the setter's copy, and libGTASA's inlined frames say whether the original called it or assigned the member

Family: calls

**Symptom:** a class template's member comes out after one of its own inline members in ours and ahead of it in the
original, with the same bytes. TaskSeekEntity.obj's `CTaskComplexSeekEntityAnyMeans<CEntitySeekPosCalculatorXYOffset>::Clone`
came out at 696220, after SetEntitySeekPosCalculator, where the original has it at 696030, ahead of
CreateFirstSubTask (6960b0), ControlSubTask (696160) and the setter (696280). It was one of cen8's 17 unexplained
copies. Ours called the setter:

```cpp
CTaskComplexSeekEntityAnyMeans<T> *pClone = new CTaskComplexSeekEntityAnyMeans<T>(m_pEntity);
pClone->SetEntitySeekPosCalculator(m_entitySeekPosCalculator);
return pClone;
```

The setter is inlined either way, so the code is the same. But a body that calls an inline whose copy isn't written
yet waits for it (F, in hld5's model:
[the predictor file](2026-11-28-1157-hld5s-whole-program-hold-predictor-p-f-s-puts-our-order-right-but-for-1697-of-24810-functions-and-a-call-to-a-waiting-out-of-line-function-waits-too.md)),
so Clone's copy came out after the setter's.

**Try:** look at the inlined-subroutine frames of libGTASA's definition DIE before choosing between a setter and a
plain assignment, as clang `-g` keeps a frame for every inlined call. aud132 read them for #4330 (#3750
[7241403837](https://github.com/Almamu/gtasa-pc-matching/issues/3750#issuecomment-7241403837)). libGTASA's Clone
(its TaskSeekEntity.h:1031, armv7 and arm64) has a local `p` at :1033 typed `CTask *`, and two inlined frames: the
constructor (call line 1033, with the XYOffset constructor, CVector and CTaskTimer under it) and
`CEntitySeekPosCalculatorXYOffset::operator=` (call line 1034). There's no SetEntitySeekPosCalculator frame. unx's
#4330 writes it so (src/Game/Task/TaskSeekEntity.h:773-780):

```cpp
CTask *p = new CTaskComplexSeekEntityAnyMeans<T>(m_pEntity);
((CTaskComplexSeekEntityAnyMeans<T> *)p)->m_entitySeekPosCalculator = m_entitySeekPosCalculator;
return p;
```

Android's TaskSeekEntity.h:913-918 has the same text. It came from Android's own DWARF pass (#2378, 2026-11-06), which
replaced the setter there while PC still had it, and our `CTaskComplexSeekEntity<T>::Clone` (TaskSeekEntity.h:264)
already had this form. So the form is backed by the text, not chosen to steer a hold. The cast is the DWARF's, as `p`
is a `CTask *`. Clone's copy goes to 696030, and five more TaskSeekEntity.obj rows move onto their addresses with it
(CreateFirstSubTask, ControlSubTask, FollowPedFootsteps' `??_E`/`??_G` and the setter). seq3 291 → 290, strict +6 at
address and +5 byte-exact, and every 64-shift cwprobe map is the same. TaskSeekEntity.obj and its 15 game readers
differ only in COMDAT order. A setter called where libGTASA has no frame for it is worth checking wherever a copy waits
on an inline of its own class.
