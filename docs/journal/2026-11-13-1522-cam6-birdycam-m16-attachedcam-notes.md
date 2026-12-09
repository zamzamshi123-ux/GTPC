# 2026-11-13: cam6: notes on Process_DW_BirdyCam, Process_M16_1stPerson and Process_AttachedCam

**Done.** After Process_FollowCar_SA (#2279) and Process_FollowPed_SA (#2284) matched, the three smaller Camera.cpp drafts
left (#26) were measured again with what those two taught. None matches; `CCam::Process_DW_BirdyCam` (51b850) goes from
14 hunks to 10 by the sequence diff with stack offsets masked. `CCamera::CamControl` (527fa0) wasn't worked on.

**Learned.**

- BirdyCam: `nNumLamp1`'s zero belongs at its loop, after the two searches (docs/symptoms/2026-11-13-1522-*). The four
  arrays in Android's order give the same code as the draft's. What's left is the frame: ppResults1 and ppResults2 are
  two 512-byte slots with the same sort key, and the original has them the other way round; scanPos2's z product sits
  in targetForward's own slot. Android's member stores for the source's lerp are further off (0x34 bytes shorter).
- M16: the count cam5 measured is of locals first referred to ahead of StickBetaOffset. Dummy locals at the function's
  end change nothing (1 to 8), unlike in Process_FollowCar_SA, where the temporaries that mattered were the inliner's
  and a local anywhere counted. Android has no candidates left there: bZoomOut and bZoomIn can't be PC's (SniperZoomIn
  is only called when SniperZoomOut returned false) and the mouse is read once. ClipBeta `inline` changes nothing in it.
- AttachedCam: a sweep of 1 to 8 initialised dummy locals has period 8: the first sum comes right with 1, the second
  with 5, never both, which is cam2's finding (the two pairs of operator+= temporaries need four more symbols between
  them) seen from the count. Everything in it is already Android's text.

**Decided.** nNumLamp1's place differs from Android's declaration list; the function is a draft, so nothing is tagged
yet, and its comment says so for whoever matches it.

**Pins.** No file-scope change. `il-dump.py --grep 'gHCM|gHandShaker|TheText|BUSTED'`: TheText 31, gHandShaker 47, gHCM
13, the BUSTED string 26.

**Next.** BirdyCam's frame with `tools/frame-model.py` (53 variables; the original's slots have to be read off the asm
first, as the instruction streams don't line up for `frame-model.py original`). M16 needs four to seven PC locals ahead
of the stick offsets that neither the asm nor Android names. CamControl is untouched.
