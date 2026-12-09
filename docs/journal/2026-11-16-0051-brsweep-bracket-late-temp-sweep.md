# 2026-11-16: brackets as a late-temp lever on the recorded tv requirements (brsweep)

**Done.** Revisited the late-temp requirements with #2736's bracket counts. Notes only; no code changed.
- `CAESoundManager::Service` (4f0000, FAKEMATCH #2340): 48 single brackets (fmE3's brk.py) plus 13 hand-placed
  ones, scored with the batch compiler. Exact: a whole-right-hand-side bracket on `float freq` together with either
  tagged product bracket, or round `ContenderSoundVolume`'s lone GetListenerVolume() call. None is backed: line-diff
  marks freq's bracket as a shift of ours alone (1344:73 is three columns short of Android's text, four of the
  bracketed one); the unpausable arm has no rows (clang tail-merged it); the unpaused arm's continuation (1425:63)
  fits 8 tabs bare or 7 and a bracket. The tag stays as it was.
- `CCollision::ProcessColModels` (4185c0, #2344/#2443): libGTASA's rows refute every bracket on both wheel statements
  and on the Sqrt lines (symptom 2026-11-16-0051). With tvhook: X is the k/i loop's address add, so only code ahead of
  that loop moves it, and the function has no float arithmetic of its own there; Sqrt-line brackets give P 3359
  (3 mod 4) but keep X on 3 mod 4 with T 3832 (4 bytes, the disk loops' [base + index]); two of them open an early pool.
- `CMenuManager::PrintMap` (575130) was claimed by asm10 and left alone. Brackets can't serve it anyway: it needs fewer
  late temps (d = 4), and a bracket only adds them.
- Others: 5ea220 already matches (FAKEMATCH #2658, a split members' order, no late temp); 4dfe30's gap is the creation
  order of two temps on one line, not a count; carai's #2674 needs c1 numbers, which brackets don't make.

**Next.** #2344 needs late temps ahead of the k/i loop from a header inline (TestSphereBox is inlined six times
before it), which is a change for every unit using it; #2340's backing would have to come from reading Service's
other wrapped statements to fix the audio files' continuation indentation.
