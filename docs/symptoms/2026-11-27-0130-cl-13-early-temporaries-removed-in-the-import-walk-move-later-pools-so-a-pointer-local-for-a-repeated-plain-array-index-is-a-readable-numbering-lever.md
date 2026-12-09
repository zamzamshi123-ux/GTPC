# cl 13: early temporaries removed in the import walk move later pools, so a pointer local for a repeated plain-array index is a readable numbering lever

Family: locals

**Symptom:** a cl 13 function matches only with a pad of unused locals that moves C2's late pool boundaries, and
every readable form tried adds or removes too few symbols. The proof said that early (c0) temporaries don't matter for
the target's numbers. CTrain::DoTrainGenerationAndRemoval (6f7900, #2101) had a 20-local count pad, and the
search-and-fill loop's late number had to be at most 682 (the rank wrap).

**Try:** name a repeated plain-array address with a pointer local. c13 (#4213, 2026-11-26, which closed #2101) re-ran
c2b2's pool-hooked replay (kit in zsrv's scratch `fm/c13/k2`) and found the assumption was half right:

- Early temporaries *added at the top* don't move the late pools (c2a's measurement still holds there).
- Early temporaries *removed inside phase A*, the import walk, do: they move later c1 pool boundaries. Naming a
  repeated address expression removes the repeats' temporaries there.
- The repeat must be plain IL that C2 merges anyway, so the pointer changes no code. A pointer for a repeated
  *inline call* (FindLinkPointer in carctrl) does change code: expansions are never merged. So does a member pointer
  used for every access (`CAutoPilot *pAutoPilot = &pVehicle->AutoPilot` in PickNextNodeToFollowPath, 445 lines off):
  cl doesn't fold it back into the base register's addressing.

DoTrainGenerationAndRemoval now builds each of its five node positions through a pointer (main's train.cpp:901, :931,
:956, :978 and :1014):

```cpp
CTrainNode *pNode = &pTrackNodes[GenTrain_Track][GenTrain_GenerationNode];
CVector TrackCoors(pNode->GetCoorsX(),
                   pNode->GetCoorsY(),
                   pNode->GetCoorsZ());
```

With c2b2's four merges (the station's and the train loop's Dist made the function's one Dist, and the second pTrain
and pCarriages declarations made assignments), the loop's number goes from 711 to 680, and the normalised listing
diff is 0 of 658. The pointers alone take it from k = -8 to -5. The LS-station test after CreateMissionTrain indexes in
place: reusing the pointer there is 980 bytes off from +ba (it isn't reloaded after the call).

aud92 passed it. Each pNode is used (three reads), names the generation node, and carries every read of it in its
lookup. The in-place LS test is libGTASA's and Android's own form. It isn't forced: re-taking the pointer after the
call, or assigning the arm's pNode in the loops instead of a shadowing declaration, also match, so either is optional
polish. Each merge removes a shadowing declaration, and libGTASA's DWARF has Dist in the station block as the
comment says.

**Also corrected (c13):**
- **The inliner's frequencies for a `while`.** `while (i < N) { ...; i++; }` with a `break` isn't a `for`. Measured on
  #2303's side loop, its body runs about 9.5 times the entry's frequency (a `for`'s 5), and the code after it gets no
  exit leak: 3.6 times colder than after the `for`, as after a do-while
  ([11-13-0801](2026-11-13-0801-the-inline-weight-is-the-cost-over-the-blocks-frequency-and-a-for-leaks-its-loop.md)).
  `for (...; i < 4 && !bDone; i++)` without the `break` is 1.17 times hotter after the loop.
- Android's `if (!x) continue;` and a wrapping `if (x) { }` give identical frequencies (#2820).
- #2303 has no single cooling factor that fits: the car arm and the bNearestCoors block share f = 0.1133, and need
  g <= 0.285 and g > 0.415.

#2104, #2303, #2820, #2672 and #2686 stay as they were, with each assumption marked confirmed, contradicted or
untested on its issue. #2104 has no plain-array repeat to name.
