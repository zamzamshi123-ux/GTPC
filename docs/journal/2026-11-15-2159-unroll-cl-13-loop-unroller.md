# 2026-11-15: when cl 13 unrolls a loop, read from C2.DLL (unroll)

**Done:** found cl 13's loop unroller in C2.DLL (copy in ida/unroll, routines renamed `lur_*`): it is `lur.c` (its
asserts name the file; `-NoLUR` turns it off), run from the global optimiser (lur_main 107814de) before the loop
optimiser. lur_analyse_loops (1078149f) classifies each innermost loop (lur_classify_loop 10781849), lur_factor_counted
(10796530) counts the body and picks a factor, lur_mark_invariant_store_loops_15 (10796bdc) vetoes loops with a constant
store through a counter-indexed address, and lur_try_counted (107998cd) does a full, exact or leftover-loop unroll.
The routine at 1074650f that #2579 named loop_unroll is the loop optimiser's induction-variable rewrite (renamed
loop_iv_rewrite_NOT_unroller). Checked with a five-site logging hook (ida/unroll/kit/unhook.py) on 22 tiny loops (u1-u5)
and CSkidmarks::Render's variants: every verdict and factor was the predicted one.

**Learned:**
- The unroll rule is in symptom 2159: a constant (or invariant) store through an address computed from the counter by
  adds and multiplies keeps a loop rolled; so do a call, 16+ blocks, equal memory load and store counts, a leftover loop
  in an integer loop, and an integer body over 50 instructions. The factor is the trip count's largest divisor from 10
  down (8 if none) or 4 for an unknown count.
- In an assignment tuple the operand at +28h is the SOURCE and +2Ch the DESTINATION (a constant store has a kind 7/8/9
  operand at +28h). ida/latch's ivhook prints +28h as `Pd` and +2Ch as `Ps`, so read its d/s labels the other way round.
- 720640: Android's `&m_3d[Point * 2 + 1]` is what keeps the loop rolled (its SetU of 1.0f). Every form that computes
  the second vertex's address early through a pointer loses that store; the closest backed-looking form (`vert`
  reassigned for the second vertex) is 34 bytes, and forms that keep the loop rolled with the first SetU by index are
  178. No natural form found; the requirement is in the draft's comment.
- 5dad00: the C824 set is filled by the IV rewrite (1074650f, at 10747f70), two symbols per rewrite; the +21h&10h flag
  is bit 1000h of an operand's flags word, also read by the colouring. Not decoded further.

**Next:** decode the +14h bit 1000h operand flag and the IV rewrite's C824 insertions with a hook (5dad00's pair
refusal); for 720640, a form where the vertex stride's last address precedes the second SetPos while a counter-indexed
constant store remains, and the scheduler's placement of the 1.0f store.
