# 2026-11-13: FAKEMATCH workarounds read off the logging compiler, middle of fmlogA.tsv (fml6)

**Done:** the middle of fmlogA.tsv (fml1 took the top, fml3 the bottom), skipping Almamu's issues from the last day,
pads, static helpers, tools, RenderWare and count-fragile functions. Each workaround was logged with and without it.
- Tags dropped, the workaround being the original's form:
  - #677 CdStreamInit: the store in both arms is joined by `merge hoisted` after register allocation; the rt == 1 arm is
    the block pTempBuffer lives through (prio 34 against rt's 36).
  - #1730 CRadar::LimitToMap: Android's int-typed `?:` renumbers the converted limit's temporary (tv228 for tv195), whose
    hash sorts the sum ahead of the scale; per-arm int16 conversion (the if/else) keeps tv195.
  - #2006 WellBufferMe: the stored and reloaded difference is a common-subexpression temporary (tv194 in `frame refs`),
    which only the subtraction written twice makes.
  - #1736 CTaskSimpleFacial::ProcessPed and #808 RenderEverythingBarRoads: the `else` keeps the first `return true`
    (`merge tail ... kept jmp@165`); bUnderwater is threaded (`retarget known`) only through constant stores.
  - #930 SetupSuspensionLines: the fxch needs a third x87 range (the product's CSE temporary) ahead of the two multipliers.
  - #791/#778: unrolled loops store from a zero of their own (new symptom).
  - #1120 CastShadowEntityXYZ: an address-taken Xaxis is live with everything in its scope (frame log), so the block is
    the original's scope. #635 CCutsceneObject: named matrices (`lea` again, a temporary passes eax) whose destructor runs
    before SetWasPostponed.
  - #814 RenderWeaponPedsForPC: two steps in the asm, and cl never copies a mid-function block.
  - #871 GenerateHeli: one fstp after the inlined Max's arms join (Android's direct assignment stores in each arm), and z
    has a slot of its own. #786: `mov bl, 1` is `= 1` (`++` gives `inc bl`). #691: `movzx/dec/jne` is a switch.
    #769: the block address has a live range of its own, which only a named pointer gets.
- Natural forms now matching: #898 (Android's keyTime local with the product bracketed), #1028 (`(-OrientationDiff) *
  10.0f`, the same `mul (paren (neg ...))` as the split statements), #1814 (pedToTarget declared and assigned at
  Android's place), #915 (Android's y and x, declared for the function), #663 (Android's nested ifs on t.z with the
  negated test), #1188 (bracket kept; a named increment gives the same code).
- Not fixed: #2055 (a named mass local stays a variable, not a paren; new symptom).

**Learned:** symptoms 2026-11-13-1344-*.

**Next:** fmlogA's middle still has #1208 (always-true test vs inline weight: try #2226's folding range check), #957,
#1163, #973, #1503, #831, #800, #795, #1273, #1233, #1223, #1261, #1157, #1075, #878, #2018, #2168 and the RenderWare ones.
