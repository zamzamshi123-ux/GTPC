# 2026-11-11: FAKEMATCH cleanups, #841 and forms no less natural than Android's

## Done

- `CControllerConfigManager::LoadSettings` (#841): Android's `FileIsValid` flag and structure, with the two checking
  loops as `while`s, which keeps `MakeControllerActionsBlank` a call.
- Tags dropped where our form is as natural as Android's or more correct, under the 2026-11-11 rule (only code bent to
  suit cl that reads worse than Android's is a FAKEMATCH): `toupper`'s and `isprint`'s `(uint8)` casts (#386, the
  `isprint` half of #859), `IsDummyPointerValid` written as Android's `IsObjectPointerValid` (#613), the explicit
  `ENTITY_TYPE_NOTHING` case (#870), the gang flag tested on its own (#741), `GetDamageEntity()` read once (#885), and
  locals for `TheText.Get` and `&aGarages[n]` (#568, #779). Each keeps a plain comment saying where it differs from Android.

## Next

- #859's `rwsprintf("%c", (RwUInt8)separator)` cast stays tagged: a cast in a `%c` argument isn't more natural than none.
