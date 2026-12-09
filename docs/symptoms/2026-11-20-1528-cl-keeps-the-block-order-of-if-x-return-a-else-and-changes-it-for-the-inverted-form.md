# cl keeps the block order of `if (x) return a; else {...}` and changes it for the inverted form

Family: flow

**Symptom:** libGTASA's rows put the statements after an early return one level deeper (a block), with the epilogue
on the closing brace (a return per path), and Android's text writes that block under the opposite test
(`if (!x) {...; return b;} return a;`). Clang gives the same code for both, and Android's form is tens of bytes off
under cl.

**Try:** keep the early return's test and put the block in an `else`. cl 13 lays the then-arm first
([11-14-1140](2026-11-14-1140-both-exes-lay-out-the-then-arm-first.md)), so the test's sense decides the block order,
and the `else` gives the rows' depth without changing it. nst (#3602) landed three depth-only blocks, and each matched
only in this form:

- `CTaskSimpleInAir::MakeAbortable` (678dc0): brace epilogue (1067:1), but only 1058:4 is at depth 3. 1060:11 is
  `m_pAnim = NULL`'s `=` at depth 2, and 1055:6 fits `if(` at depth 2 or `if (` at depth 1, so the block's whitespace
  is mixed ([11-19-2311](2026-11-19-2311-a-column-that-stays-put-whatever-the-blocks-depth-is-the-lines-own-mixed-whitespace.md))
  and the rows don't show the `else`; by line count, the weakest evidence, `if (bAbort) {...; return true;} return
  false;` fits 1053-1067 better. That form is 68 bytes off at +11, and Android's `return bAbort` form differs too, so
  this one stays as cl's choice:

  ```cpp
  if (!bAbort)
      return false;
  else
  {
      if (m_pAnim)
      {
          ...
      }
      pPed->m_nPedFlags.bIsInTheAir = false;
      return true;
  }
  ```

- `CTaskSimpleClimb::TestForClimb` (6803a0): `if (!ScanToGrab(...)) return pGrabEnt; else { fGrabHeading = -9999.9f;
  return NULL; }`, fGrabHeading at depth 3 (3070:17). Android's `if (ScanToGrab(...)) {...}` is 21 bytes off at +114.
- `CTaskComplexGotoDoorAndOpen::CreateFirstSubTask` (66bd40): `else if (m_bDoor) return NULL; else { m_bOpenedDoor =
  true; ... return p; }` (6650:17/6651:12 at depth 2). The second `p` (6651) has a location and its own DWARF lexical
  block, which starts at the 6650 store, so the store and `p` share one block. Android's `else if (!m_bDoor) {...}
  return NULL;` gives the same depths but is 132 bytes off at +84, and the test's load and branch share 6644:10, with no
  `!`.

`CTaskComplexKillPedOnFoot::MakeAbortable` (625e40) takes the same form with two returns, `if (m_pSubTask == NULL)
return true; else return m_pSubTask->MakeAbortable(...);`, which gives the same bytes as `if (m_pSubTask == NULL)
return true; return ...;`, where Android's `if (m_pSubTask) return ...; return true;` is 24 bytes off at +14. The rows
don't decide between the first two: the call's return is at depth 2 (5161:22), but so is the test (5158:7 branch,
5158:8 load, `!m_pSubTask` at depth 2 or deeper), so nothing shows an else arm. With a float test the sense also
picks `jp` or `je`
([11-20-1052](2026-11-20-1052-cl-picks-between-row-fitting-forms-by-a-float-tests-sense-jp-or-je-after-test-ah-41h.md),
`CHeli::SearchLightCone` 6c58e0 here too). A bare block after the early return is the same `else`
([11-20-1048](2026-11-20-1048-a-bare-block-after-an-early-returning-if-was-the-ifs-else.md)).

**A DWARF block local (cnr, #3660):** the block can show in the DWARF instead of the rows. `CWanted::CanCopJoinPursuit`
(562f60, static) has `pCopToBeDisplaced` in a lexical block (1011), so its statements were in braces after the early
return. The `else` form landed, same bytes:

```cpp
    if (nCopsInPursuit < nMaxCopsInPursuit)
        return true;
    else
    {
        CCopPed *pCopToBeDisplaced = ComputePursuitCopToDisplace(pCopPed, ppCopsInPursuit);
        ...
        return CanCopJoinPursuit(pCopPed, nMaxCopsInPursuit, ppCopsInPursuit, nCopsInPursuit);
    }
```

Android's `if (nCopsInPursuit >= nMaxCopsInPursuit) {...} return true;` fits the rows as well, and loses cl's block
order. Without a block, no `else` is backed: `CPedGroupIntelligence::AddEvent` (5f7470) and
`CConversationForPed::IsPlayerInPositionForConversation` (43ac40) are flat in libGTASA, and cl keeps the original's
first return copy only with an `else`, which their rows don't show; cnr found no other form, and they're unchanged.

**Swept (erf, #3805).** erf's `fm/erf/scan.py` finds this without compiling: it compares each uniquely named local's
block depth in libGTASA's variable trees (dwl's map, variable-less blocks pruned, abstract-origin trees skipped) with
our text's, and lists the functions where the DWARF is deeper and ours has an early `return`/`continue`/`break` at the
declaration's indentation before it (25 of 155 mismatches). Four landed in this form, each with the DWARF block, the
body rows one tab deeper in libGTASA, and the test kept as ours, same bytes:

- `CColSphere::IntersectEdge` (4100e0): `beta`, `tPlus`, `tMinus` (72-74) in a block after the `alpha < 0.0f` test
  (66:5); rows 86-96 +1 to 0;
- `CTagManager::GetAlpha(CEntity *)` (49cf90): `pTag` (149) in a block after the GetRwObject test; row 150;
- `CWanted::SetPursuitCop` (563060): `i` (1180) in a block that starts right after the test's branch (+0x18), with
  the while's block nested in it; the `!` stays, from the test's columns
  ([11-20-1705](2026-11-20-1705-a-null-tests-spelling-shows-in-where-the-pointers-load-sits-on-the-if-line.md));
- `CTaskComplexUseScriptedBrain::CreateNextSubTask` (6359c0): `pTask` (6667) in a block after the FINISH_BRAIN test.
  Its last return, 6676:11, is at depth 3, so the inner `if (pTask) return pTask->Clone();` takes an `else` as well.

cl gave the early return and the `else` the same bytes in all four. erf2 (#3811) did the same for a `break`:
`CEntryExit::WarpGangWithPlayer` (43f1f0), `vDir` and `fDesiredHeading` in a block from 1717, is now `if (!bCanWarp)
break; else { ... }`. Check the rows before trusting the scan: a function whose offsets differ across the whole body
(mixed whitespace, #3454) or a mobile body (CPostEffects::SpeedFX's aspectAdjust block) can't say, and doc23's
[11-22-1124](2026-11-22-1124-a-dwarf-block-under-an-if-doesnt-brace-pcs-body-when-the-exe-has-the-early-return-layout.md)
case (FollowLeaderAnyMeans, 548:22 at neither depth) stays undetermined.

**Not always free (abs #3827, rct2 #3829).** `CWorld::CameraToIgnoreThisObject` (563f40, World.cpp:1105-1130) has the
DWARF block and the rows. Android's `if (IsModelIndexADoor(...)) { return false; } else { flagCollide, bPedMode, switch
}` gives an exact r15c splice, with block 5708/5710 and the rows one tab deeper. But in PC's 563f40 the `return false`
arm comes after the switch's code. Under cl 13 the braced `else` form lays the return arm first and is 39 bytes off from
+14. `if (...) return false; else { ... }` is off as well (Android's whole text: 43). Our early return, with the locals
at function scope, matches. The test's sense is the same in every form, unlike the inverted forms above, so the `else`
is what moves the block. In erf's four functions the same `else` was free. So try it, and keep it only if the bytes do.
rct2 tagged the site `FAKEMATCH (#3818)` (World.cpp:604-605 (at 739c0a5c1)), since the rows contradict ours and PC's
bytes don't rule Android's form out.

**The final return after the `else` (l0s, ol0's #4168).** One braced `else` form does give PC's bytes: the switch inside
the `else` and the final `return true;` after it, at function level (main's World.cpp:813). That is also the form
libGTASA's two line-0 epilogues give exactly (r15c), and colfit fits 9 of its 10 rows. The 39-byte form above has the
final return inside the `else`, as Android's does
([11-26-0320 line 0](2026-11-26-0320-a-reversed-line-0-row-means-androids-text-writes-an-exit-in-more-places-than-the-original-and-line-0-epilogues-mean-another-return-structure.md)).

Since the maintainer's 2026-11-24 "Readable is enough" ruling ([CONTRIBUTING.md](../../CONTRIBUTING.md)), a readable
form that libGTASA or Android contradicts needs no FAKEMATCH tag, and the tags here that rest only on that are
history. The evidence is still how to read what the original wrote.
