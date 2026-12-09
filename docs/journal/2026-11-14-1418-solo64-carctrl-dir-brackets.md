# 2026-11-14: solo64, carctrl.cpp's bracketed `(DirXb * 0.01f) * Invert` lines

**Done**
- Listed every bracketed link-direction product in carctrl.cpp: ClipTargetOrientationToLink (422760, matched, the
  other operand order), PickNextNodeToChaseCar (426ef0, draft), PickNextNodeToFollowPath (427740, matched),
  DealWithBend_Racing (428040, matched), PickNextNodeRandomly (42de80, draft), GenerateOneRandomCar (430050, draft),
  SteerAICarWithPhysicsFollowPath (434900, matched), SteerAICarWithPhysicsFollowPath_Racing (435830, matched) and
  UpdateCarOnRails (436540, draft). None had a tag.
- line-diff and `lines.py --cols`: wherever libGTASA has rows for these lines, the FindLinkPointer, the byte's load, its
  conversion and the `* 0.01f` sit at the statement's first column, and only the outer `*` and the Invert member have
  their own. Android's unbracketed text gives the same hunk as ours. One column is a macro's expansion, so the original
  wrote a macro, and the bracket cl needs is the macro body's (symptoms/2026-11-14-1418).
- `UNK_MACRO_422760(d)`, `((d) * 0.01f)`, file-local in carctrl.cpp, at all of them but GenerateOneRandomCar (held by
  zsrv's steam2). The five matched functions still match; the three drafts give byte-identical try-func diffs. All the
  structural hunks are gone (same-count spacing only). Without the macro body's brackets four of the five matched
  functions fail (435830 doesn't care), so the bracket is needed and is now where the rows put it.
- ClipTargetOrientationToLink: the rows have the macro first and `* InvertDirLink` second; that order matches as well.
- Racing (435830) has no rows for these lines in libGTASA (mobile's function skips from 8256 to 8297), so it follows the
  others.

**Learned**
- A same-statement bracket cl needs, where the original's row has one column over the whole bracket, is a macro's body
  rather than a FAKEMATCH: read the columns before tagging.

**Next**
- GenerateOneRandomCar's eight sites (430050) once steam2 releases it, and the same product in Route.cpp and
  trafficlights.cpp (the macro would then belong in pathfind.h; Android's autopilot.cpp has it too).
