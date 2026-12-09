# CRunningScript's object and char area checks (#58)

**Done:** `ObjectInAreaCheckCommand` (`489150`) matches, from Android's script5.cpp, once `LatestCmpFlagResult = FALSE`
moves from its declaration to after the position is read: with Android's initialiser cl stores it at the top and reads
`CurrCommand` straight from the stack, where the original loads it into `eax` first. script5.cpp now includes
CutsceneObject.h, for the object pool's `GetAt`.

`CharInAreaCheckCommand` (`488b50`) is a draft, 0x34c bytes against 0x370. Moving its flags the same way gets the
start right only with `SkipRestOfCheck` still set where it's declared; past that the original has no `IsWithinRange`
(the range tests' cases set `LatestCmpFlagResult` directly) and `TargetZ1` and `TargetZ2` swap slots.

**Next:** for `CharInAreaCheckCommand`, try writing the range tests as setting `LatestCmpFlagResult` through the
command switch inside them, without `IsWithinRange`.
