# 2026-11-11: FAKEMATCH cleanups, #471, #481, #588, #707, #830, #842, #901 and part of #769

## Done

- `CGeneral::LimitRadianAngle` (#471): `MAX(-25.0f, x)` then `MIN(25.0f, x)`, two statements.
- `CTimer::Update` (#481): Android's compound assignment with its quotient in brackets, the documented form for a
  compound assignment's quotient.
- `COnscreenTimer::AddClock` (#588), `CScriptResourceManager::AddToResourceManager` (#901) and
  `CControllerConfigManager::GetFirstKeyboardControllerText` (#842): `while` loops with the counter set where it's
  declared.
- `CMessages::InsertNumberInString` (#707): the length loop is a `for` over the pointer.
- `CShadows::Init` (#830): the index list is filled in a loop through a stepping pointer, which cl unrolls.
- `CTaskSimplePlayHandSignalAnim::ProcessPed` (#769): `CObject::nNoTempObjects` is `uint16` now, so its cast went. The
  `pBlock` local in `~CTaskComplexPlayHandSignalAnim` stays tagged.

## Learned

- Three new symptoms: a counter zeroed ahead of other initialisers is a `while` loop, a loop unrolled into constant
  stores walks a pointer, and a length loop with its own pointer is a `for` over it. And the two-statement clamp.

## Next

- Commented without closing: #470, #534, #703, #746.
