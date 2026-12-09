# 2026-11-15: 45f380's ScaleAll verdict, edi's -1 and what's left (s45)

**Done:** read `inl_score_site` in C2 for what makes a loop callee weigh about twice its `early`: a loop term
`cost78 * b / 254` from the callee record's byte +4Ah (symptom 2026-11-15-2133). `CReplay::PlayBackThisFrameInterpolation`
(45f380) now forces ScaleAll's loop inline through a draft-only helper, 132 -> 65 masked (rank-drafts).

**Learned:**
- ScaleAll weighs 76 (39 + 37). At the camera case's 0.2333 it scores 111; inlining needs 50 or less, or a site at 1.09 or
  more, and only a second loop could give that. Its other callers (86) call it in the original from hotter blocks, so the
  original's two copies weren't ordinary inline calls.
- The original's copies end each row with `cmp eax, 0Ch; jle`, so the loop runs `i <= 12; i += 4`. Steam's VC10 copy does
  the same. Putting that form in Matrix.h leaves 45af40 unchanged but flips PedGroup.cpp's pad-tuned sub_5f7800 (9 bytes),
  so it stays in the draft's helper.
- edi's -1 follows from the inlining. With the two calls, Interpolation's extra pushes give it edi. The pool handle's save
  already matches since #2683.
- With rotation off in a logging C2 as well, 66 masked lines remain (83 rotated). The outer loop must not rotate while
  ScaleAll's loops do. An increment `for` does that but halves the body's frequency, and the argument GetSlot calls then
  stay calls (313).

**Next:** find what stops only the outer loop rotating without lowering its frequency. Then the smaller items listed in
the draft's comment: the head's `lea`, the GetSlot test operand order, the RwMatrix `add eax, 10h`, the products' load
order and pTimeAdvanced.
