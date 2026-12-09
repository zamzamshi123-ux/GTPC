# A virtual inline after the anchor's other virtuals in the original had its body after the functions ahead of it, and a template used only by held functions comes out ahead of them

Family: classes

**Symptom:** Bmx.obj's FindWheelWidth and BlowUpCar copies (6c0550, 6c0560) come out after GetFrameOffset in the
original, while SetUpWheelColModel and BurstTyre (6bf9b0, 6bf9c0) come right after the constructor, as all four do in
ours (rst's lead). MemoryMgr.obj's `CStack<int, 16>` copies (72f5d0-72f600) and CMemoryHeap's GetMemorySize,
GetBlockSize and GetBlockId (72f610-72f630) come after freeAlignPC, the last function of cl's first pass, ahead of the
held InternalRealloc; ours has the three statics at the head and the CStack copies in pass 2, ahead of PushMemId.

**Try:** cpx's black boxes on the real cl 13 (`/O2 /Gy /GX /MT /J`, no `.pch`, scratch `cpx/t/b1-b3.cpp`, `m1-m3.cpp`):
- **Bmx.** b1 (the four in class) gives ours: the constructor, all four in body order, then the destructor. b2 and b3
  (FindWheelWidth and BlowUpCar declared in class, defined in the .cpp after the last pass-1 function, `inline` or
  not) give the original's: the constructor, SetUpWheelColModel, BurstTyre, ..., GetFrameOffset, FindWheelWidth,
  BlowUpCar, `??_G`, then the held functions. That's v12/v13's rule (a virtual whose body is parsed after the anchor is
  written at its body's place, docs/symptoms/2026-11-27-0958-cl-13-writes-an-implicit-*). No source has that form:
  Android's Bmx.h has all four in class, libGTASA's line table puts their code at Bmx.h:42-45 and libGTASA binds all
  four weak. The bytes can't tell an inline copy from a plain definition, so the form would be unbacked; not landed.
- **Templates used only by held functions.** m3: a global `St<int, 16>` and its push and pop called only from held
  functions give `..., last pass-1 function, St(), push, pop, held functions`: the original's CStack run. m1, where one
  user is in pass 1, gives the copies right ahead of that user. In-class static inlines called only from held
  functions still come out at their body's place, at the head (m1, m3), so the original's GetMemorySize, GetBlockSize
  and GetBlockId after the CStack run aren't explained by an in-class body. libGTASA has them in class
  (MemoryHeap.h:126, :128, :129, declaration and code on one line) and private. A lead, untried: MemoryHeap.h
  (Animation/) reached from the original's precompiled header, as precompiled copies come out at the end of pass 1
  (pcc.py's m2).
