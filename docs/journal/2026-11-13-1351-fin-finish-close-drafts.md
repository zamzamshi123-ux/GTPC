# fin: finishing close drafts with the logging compiler (2026-11-13)

Targets from the coordinator: CAESoundManager::Service (4f0000), CreateRoadsignAtomicA (6feda0), and triage.txt rows
within about 10 bytes that nobody else held (5fc4a0, 4e50e0). CRope::Update (557530, mtx) and CreateInstance (4c9680,
Almamu's ch20) were claimed by others minutes before, and ProcessEntityCollision (5e2530) already matches.

- **5fc4a0 CPedGroupIntelligence::Process matches**: the 8-pass resync loop written out as eight `if` statements; the last
  pass then jumps to the flag test's true side as in the original (symptom 1351-a-flag-set-in-a-loop...).
- **4f0000 CAESoundManager::Service, 60 normalised instructions -> 5 bytes** (the original's length):
  - TimeNow's two ranges (colour log): the paused arm's TimeNow had prio 15 against the temporaries' 18, the unpaused one
    24. Android's per-inner-arm `m_TimeLastCalled = TimeNow;` in the paused arm raised its TimeNow to 26 (eax), and
    `m_TimeLastCalled = CTimer::GetTimeInMilliseconds();` once after the unpaused arm's test made the global its own range
    (prio 18, ecx), TimeNow dropping out there. Every byte up to the start-percentage loop then matches.
  - the three `test byte ptr [m], 10h`: brackets round GetRelativePlaybackFrequencyWithDoppler's returned product (sched
    log, symptom 1351-a-load-and-test-split...).
  - left: the start-percentage loop's `GetPlayTime() * m_VirtualChannelSoundLengths[i]` (commute: walking pointers
    tv2782/tv2701, hash (n mod 4) * 4000h). Both numbers moved by 2 (mod 4) flips it; the natural edits tried move them
    by 0 or 1, and the one that moves them by 2 (`GetCurrentTimeInPauseMode()` in the paused TimeElapsed) breaks TimeNow.
- **6feda0 CreateRoadsignAtomicA**: still 16 bytes. The commute log shows the y sums need tv1098 > trans.y > scale.y at
  once, so no renumbering of trans can do it; the vertex values' temporaries have to move up. 33 or more `(x * 1.0f)`
  bracket pairs ahead of the loop MATCH (30 don't: temporaries and split members both move in pools of 32), so the
  original makes about one more pool of C2 temporaries before the vertex loop. Not Android's CRGBA, NULL initialisers,
  RwV3d or static vtab, trans forms.
- **4e50e0**: voice locals give the original's call order but an 11-byte-shorter function.

Helpers in build/fin/ of the worktree (lc.sh logging compile, tf.sh try-func + nd, var.py text variants, col.py colour
nodes by order range, lv.sh/lvr.sh variant + commute line + score).
