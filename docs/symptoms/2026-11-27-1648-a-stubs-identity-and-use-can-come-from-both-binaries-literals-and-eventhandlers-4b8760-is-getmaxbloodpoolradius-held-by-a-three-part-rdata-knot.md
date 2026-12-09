# A stub's identity and use can come from both binaries' literals, and EventHandler's 4b8760 is GetMaxBloodPoolRadius, held by a three-part `.rdata` knot

Family: game

**Symptom:** EventHandler.obj's stub at 4b8760 (`fld dword ptr [__real@3f400001]; ret`, 0.75000006f) has no name or
caller in any source, and our build defines it after every include as `EventHandlerReturnFloat`
(EventHandler.cpp:69, "real name unknown", was FAKEMATCH #2907). In the original it sits between TaskBasic.h's
CTaskSimpleOnEscalator group (4b8670-4b8750) and CTaskComplexSequence::IsEmpty (4b8770), so 33 copies (23 TaskBasic.h
and TaskCar.h vtable-group copies and 10 holds) were counted on its wrong side (cen5, #3750 7220570932).

**Try:** name it from the DWARF's declarations at the place, as in
[11-27-1330](2026-11-27-1330-a-stub-at-a-header-inlines-place-is-named-by-the-dwarfs-declaration-lines-and-its-use-by-a-no-location-local.md),
and look for its use in the literals of both binaries, not only in the DWARF's locals (ehs, #3750 7221466246):

- **Identity.** The only float member libGTASA's TaskBasic.h declares between OnEscalator (libGTASA's TaskBasic.h:368-390)
  and CTaskComplexSequence::IsEmpty (:2180) is `static float CTaskSimpleDead::GetMaxBloodPoolRadius()` (:814),
  declaration only, with no code and no inlined instance. Ours declares it at the same place (TaskBasic.h:325). Its
  value is CTaskSimpleDead::ProcessPed's full-grown pool, `5000 * 0.00015f` (TaskBasic.cpp:794), which is 0x3f400001
  exactly; in the exe only 4b8760 and ProcessPed (630978) load that literal.
- **Use, from the literals.** ComputeDeadPedResponse compares the squared range with 0x3f100002 (0.5625001f,
  EventHandler.cpp:2634), on PC and in libGTASA (libGTASA's 37fa20) alike, and 0x3f100002 is 0x3f400001 squared in
  float, exactly. So the use the bytes of both binaries back is:

  ```cpp
  // TaskBasic.h, in CTaskSimpleDead
  static float GetMaxBloodPoolRadius() { return 5000 * 0.00015f; }
  // EventHandler.cpp, CEventHandler::ComputeDeadPedResponse
  if (fRangeSqr < CTaskSimpleDead::GetMaxBloodPoolRadius() * CTaskSimpleDead::GetMaxBloodPoolRadius() &&
      m_pPed->GetPedIntelligence()->GetTaskFighting() == NULL && !g_ikChainMan.IsLooking(m_pPed))
  ```

  With it, cl 13 folds the product into the same literal (the build matches) and writes the copy at TaskBasic.h's
  place. libGTASA's columns
  can't decide between the product and the literal: r15c puts the pool's `vldr` at the `<` column and the `vcmpe` at
  the first `&&` for both (`fm/ehs/col`).
- **Why it isn't landed: three parts that only move together.** The trial (`fm/ehs/ehs-trial.patch`, on 8a8931c0a)
  matches, own 18 = 18, and the copy lands between `~CTaskSimpleOnEscalator` and IsEmpty. But:
  1. *The stub's literal moves to its original place* (85b900, after OnEscalator's vtable), so EventHandler's tail
     `.rdata` comes into place (85b9cc on at +0).
  2. *That removes the +8 that cancels AEWeather's -8.* AEWeather emits AddAudioEvent ahead of UpdateParameters (the
     original's own hold, with no readable lever,
     [11-27-1301](2026-11-27-1301-inside-one-function-cl-13-writes-its-new-literals-in-descending-order-of-first-reference-so-aeweathers-rdata-is-function-order-not-literal-order.md)),
     and from Camera's `.rdata` on everything is then -8: `.rdata` in place 0x40ea8 (90.23%) → 0x118bc (24.39%),
     `.rdata` objects at the address 285 → 100, `.text` 0x3d8075 → 0x3d806f. It's the cancelling pair of
     [11-27-0958](2026-11-27-0958-two-wrong-offsets-that-cancel-pass-bytes-in-place-so-measure-link-7-per-commit-and-expect-a-right-fix-to-look-like-a-regression.md),
     and aew's "EventHandler alone 24.44%, both 99.34%".
  3. *The 33 copies don't come right either.* They're out of order against Events.h's block, which EventHandler.cpp
     includes last (:64) since #4261 for #4242's `.rdata` (CEventLeaderExitedCarAsDriver's constructor copy and
     vtable), not against the stub: seq3 607 → 608.

  So the name, the use and the place land in one change with AEWeather's function order and Events.h's copies ahead of
  the task headers' in EventHandler.obj, and not before. The patch's config/matched row was edited by hand, so a
  lander regenerates it with the tools. Kit: zsrv's scratch `fm/ehs/kit` (hdrdecl.py lists a header's DWARF
  declarations between two lines; rsec-main.tsv and rsec-t1.tsv are the per-section offsets).

**Resolved (2026-11-28):** parts 1 and 2 landed in two steps.

- The maintainer's #4288 (aeh, cab4ae61a) put AEWeather's literals in the original's order, by taking the audio
  headers out of the precompiled header, and `main`'s `.rdata` fell to 75.50%.
- ehs2's #4294 (adc777a40) then landed the name and the use above, and `.rdata` went to 99.62%, with 128 → 335 objects
  at the original's address.

aud120 audited it as sound. The count payment turned out to be the DWARF's own in-class GetTask body, whose comment aud120's
#4297 corrected. Part 3 is left: the run's copies and CEventLeaderExitedCarAsDriver's vtable, 4 bytes, both
Events.h's include order in EventHandler.cpp. The whole story, with the numbers, is in
[11-28-0151](2026-11-28-0151-eventhandlers-and-aeweathers-rdata-knot-came-undone-in-two-steps-and-the-right-first-step-dropped-main-to-75-percent.md).
