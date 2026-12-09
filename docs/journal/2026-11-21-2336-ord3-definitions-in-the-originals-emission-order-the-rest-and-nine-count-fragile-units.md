# 2026-11-21: #3750 (ord3) definitions in the original's emission order, the rest that come out closer, nine count-fragile units among them

**Done:** moved function definitions (whole, with the comments right above them, nothing else changed) in 44 files,
which puts 292 of their 678 out-of-place functions in place (386 left; per file in the pull request). No byte of
the build changed; every gate passed. The before and after counts of `link7.py --compare` are in the pull request.

**Learned:** Nine of the files are count-fragile units (carai.cpp, carctrl.cpp, Init_overlay.cpp, PedGroup.cpp, EventHandler.cpp, train.cpp, streaming.cpp, StencilShadows.cpp and AEPedSpeechAudioEntity.cpp): moving definitions only renumbers symbols in their own unit, so `try-func.py SOURCE` against a matching build checks their fragile functions too, and none flipped. Camera.cpp did (Process_DW_HeliChaseCam, 51a740) and was left as it was. What's still out of place in these files is mostly functions cl holds back for a header inline
that isn't ready yet, which no definition order fixes
([symptom](../symptoms/2026-11-21-2244-cl-13-emits-a-function-after-the-files-others-when-it-waits-for-a-callee-or-an-inline.md),
in ord1's pull request).

**Next:** what's left of #3750 is listed on the issue.
